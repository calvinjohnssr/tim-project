#!/usr/bin/env python3
"""Apply the D2 patch to the CLASS source tree (idempotent-guarded).
Changes:
 1. include/background.h: enum {CLP,EDE,TAB}; struct fields gdm_eps, gdm_ac,
    wpsi_table_file, wpsi_a/wpsi_w/wpsi_n.
 2. source/input.c: parse 'TAB' for fluid_equation_of_state (+ wpsi_table_file),
    parse gdm_eps / gdm_ac, defaults in input_default_parameters.
 3. source/background.c:
    - rho_cdm multiplied by exp[-gdm_eps (1 - exp(-(a/gdm_ac)^3))].
    - TAB treated like CLP for the analytic rho_fld branch (2 conditions).
    - background_w_fld: TAB cases (w, dw/da, integral) from the loaded table.
    - background_init: load the w table when EOS == TAB.
    - background_free: free the table arrays.
    - background_derivs: the fld-ODE branch excludes TAB as well as CLP.
      (Stock CLASS writes dy[index_bi_rho_fld] for every non-CLP EOS, but
      for TAB that index is undefined; the stray write corrupted
      dy[index_bi_tau] and silently froze the conformal-time integration —
      tau table constant, thermodynamics range error. Found by direct
      instrumentation of the fork, Dec 2026.)
    - background_init: the TAB table loader parses line-by-line and skips
      '#' comment/header lines (an fscanf loop silently loaded zero rows
      from the headed table file, leaving w = -1: a pure-Lambda psi).
    - background_init: gdm closure correction. The input budget closure
      counted the unscaled Omega0_cdm, but runtime rho_cdm(a=1) carries
      T(1) < 1, so the derived Omega0_lambda absorbed a spurious
      -(1-T(1))*Omega0_cdm (=-0.0198 at the fiducial). The correction
      Omega0_lambda += Omega0_cdm*(1-T(1)) restores exact flatness of the
      runtime budget when the caller's budget is flat. Assumes Lambda is
      the closure variable. No-op at gdm_eps = 0.
"""
import sys

SRC = 'class_src'


def patch(path, pairs):
    txt = open(path).read()
    for old, new in pairs:
        if new in txt:
            print(f"  already patched: {path}: {old[:50]!r}...")
            continue
        assert txt.count(old) == 1, f"{path}: count={txt.count(old)} for {old[:70]!r}"
        txt = txt.replace(old, new)
        print(f"  patched {path}: {old[:50]!r}...")
    open(path, 'w').write(txt)


# ---- 1. background.h -------------------------------------------------------
patch(f'{SRC}/include/background.h', [
    ("enum equation_of_state {CLP,EDE};",
     "enum equation_of_state {CLP,EDE,TAB};"),
    ("""  double w0_fld;   /**< \\f$ w0_{DE} \\f$: current fluid equation of state parameter */""",
     """  double w0_fld;   /**< \\f$ w0_{DE} \\f$: current fluid equation of state parameter */
  double gdm_eps;  /**< D2 patch: exchange strength eps_ex for the cdm density law */
  double gdm_ac;   /**< D2 patch: exchange scale a_c for the cdm density law */
  char wpsi_table_file[_FILENAMESIZE_]; /**< D2 patch: file with (a, w_fld) table for TAB */
  double * wpsi_a; /**< D2 patch: tabulated a values for TAB w_fld */
  double * wpsi_w; /**< D2 patch: tabulated w values for TAB w_fld */
  int wpsi_n;      /**< D2 patch: number of rows in the TAB table */"""),
])

# ---- 2. input.c ------------------------------------------------------------
patch(f'{SRC}/source/input.c', [
    ("""        pba->fluid_equation_of_state = EDE;""",
     """        pba->fluid_equation_of_state = EDE;
      }
      else if (strcmp(string1,\"TAB\") == 0) {
        pba->fluid_equation_of_state = TAB;"""),
    ("""    if (pba->fluid_equation_of_state == EDE) {""",
     """    if (pba->fluid_equation_of_state == TAB) {
      class_read_string(\"wpsi_table_file\",pba->wpsi_table_file);
    }
    if (pba->fluid_equation_of_state == EDE) {"""),
])

# defaults + gdm reads: locate the default assignment of fluid_equation_of_state
txt = open(f'{SRC}/source/input.c').read()
old_def = "\n  pba->fluid_equation_of_state = CLP;\n"
assert txt.count(old_def) == 1, txt.count(old_def)
if 'pba->gdm_eps = 0.;' not in txt:
    txt = txt.replace(old_def, old_def + """  pba->gdm_eps = 0.;
  pba->gdm_ac = 0.676;
  pba->wpsi_n = 0;
  pba->wpsi_a = NULL;
  pba->wpsi_w = NULL;
  pba->wpsi_table_file[0] = '\\0';""")
    open(f'{SRC}/source/input.c', 'w').write(txt)
    print("  patched input.c defaults")

# gdm parameter reads: insert next to the w0_fld CLP read block
txt = open(f'{SRC}/source/input.c').read()
anchor = '      class_read_double("w0_fld",pba->w0_fld);'
print("  w0_fld read sites:", txt.count(anchor))
if 'class_read_double("gdm_eps"' not in txt:
    # insert after the first occurrence's enclosing block start: use the CLP block
    idx = txt.find('if (pba->fluid_equation_of_state == CLP) {')
    assert idx > 0
    insert_at = txt.find('\n', idx) + 1
    txt = txt[:insert_at] + \
        '      class_read_double("gdm_eps",pba->gdm_eps);\n' + \
        '      class_read_double("gdm_ac",pba->gdm_ac);\n' + txt[insert_at:]
    open(f'{SRC}/source/input.c', 'w').write(txt)
    print("  patched input.c gdm reads (in CLP block)")

# ---- 3. background.c -------------------------------------------------------
patch(f'{SRC}/source/background.c', [
    # rho_cdm exchange factor
    ("    pvecback[pba->index_bg_rho_cdm] = pba->Omega0_cdm * pow(pba->H0,2) / pow(a,3);",
     """    pvecback[pba->index_bg_rho_cdm] = pba->Omega0_cdm * pow(pba->H0,2) / pow(a,3);
    if (pba->gdm_eps != 0.) {
      /* D2 patch: exchange-law density factor exp[-eps (1-exp(-(a/ac)^3))] */
      double u_gdm = pow(a/pba->gdm_ac,3);
      pvecback[pba->index_bg_rho_cdm] *= exp(-pba->gdm_eps*(1.-exp(-u_gdm)));
    }"""),
    # analytic rho_fld branch for TAB too
    ("    if (pba->fluid_equation_of_state == CLP) {\n      pvecback[pba->index_bg_rho_fld] = pba->Omega0_fld * pow(pba->H0,2) * exp(integral_fld);",
     "    if ((pba->fluid_equation_of_state == CLP) || (pba->fluid_equation_of_state == TAB)) {\n      pvecback[pba->index_bg_rho_fld] = pba->Omega0_fld * pow(pba->H0,2) * exp(integral_fld);"),
    ("class_define_index(pba->index_bi_rho_fld,(pba->has_fld == _TRUE_) && (pba->fluid_equation_of_state != CLP),index_bi,1);",
     "class_define_index(pba->index_bi_rho_fld,(pba->has_fld == _TRUE_) && (pba->fluid_equation_of_state != CLP) && (pba->fluid_equation_of_state != TAB),index_bi,1);"),
    # background_derivs fld-ODE branch: exclude TAB (see header note)
    ("  if ((pba->has_fld == _TRUE_) && (pba->fluid_equation_of_state != CLP)) {",
     "  if ((pba->has_fld == _TRUE_) && (pba->fluid_equation_of_state != CLP) && (pba->fluid_equation_of_state != TAB)) {"),
    # background_w_fld: w value
    ("""  switch (pba->fluid_equation_of_state) {
  case CLP:
    *w_fld = pba->w0_fld + pba->wa_fld * (1. - a);
    break;""",
     """  switch (pba->fluid_equation_of_state) {
  case CLP:
    *w_fld = pba->w0_fld + pba->wa_fld * (1. - a);
    break;
  case TAB: {
    /* D2 patch: w from the loaded (a, w) table, linear in log a, clamped */
    int iw;
    double la_tab;
    if (pba->wpsi_n < 2) { *w_fld = -1.; break; }
    la_tab = log(a);
    if (la_tab <= log(pba->wpsi_a[0])) { *w_fld = pba->wpsi_w[0]; break; }
    if (la_tab >= log(pba->wpsi_a[pba->wpsi_n-1])) { *w_fld = pba->wpsi_w[pba->wpsi_n-1]; break; }
    iw = 0;
    while (iw < pba->wpsi_n-2 && log(pba->wpsi_a[iw+1]) < la_tab) iw++;
    *w_fld = pba->wpsi_w[iw] + (pba->wpsi_w[iw+1]-pba->wpsi_w[iw])
      * (la_tab - log(pba->wpsi_a[iw])) / (log(pba->wpsi_a[iw+1]) - log(pba->wpsi_a[iw]));
    break; }
"""),
    # background_w_fld: dw/da
    ("""  switch (pba->fluid_equation_of_state) {
  case CLP:
    *dw_over_da_fld = - pba->wa_fld;
    break;""",
     """  switch (pba->fluid_equation_of_state) {
  case CLP:
    *dw_over_da_fld = - pba->wa_fld;
    break;
  case TAB: {
    /* D2 patch: dw/da from the table (central difference in log a, /a) */
    int iw;
    double la_tab, l0, l1, w0t, w1t;
    if (pba->wpsi_n < 2) { *dw_over_da_fld = 0.; break; }
    la_tab = log(a);
    iw = 0;
    while (iw < pba->wpsi_n-2 && log(pba->wpsi_a[iw+1]) < la_tab) iw++;
    l0 = log(pba->wpsi_a[iw]); l1 = log(pba->wpsi_a[iw+1]);
    w0t = pba->wpsi_w[iw];     w1t = pba->wpsi_w[iw+1];
    *dw_over_da_fld = (w1t - w0t) / (l1 - l0) / a;
    break; }
"""),
    # background_w_fld: integral
    ("""  switch (pba->fluid_equation_of_state) {
  case CLP:
    *integral_fld = 3.*((1.+pba->w0_fld+pba->wa_fld)*log(1./a) + pba->wa_fld*(a-1.));
    break;""",
     """  switch (pba->fluid_equation_of_state) {
  case CLP:
    *integral_fld = 3.*((1.+pba->w0_fld+pba->wa_fld)*log(1./a) + pba->wa_fld*(a-1.));
    break;
  case TAB: {
    /* D2 patch: integral_a^1 3(1+w) d ln a' by trapezoid on the table,
       segments clipped at a; endpoint w held constant below the table. */
    int iw;
    double acc = 0., la_tab = log(a);
    if (pba->wpsi_n < 2) { *integral_fld = 0.; break; }
    if (la_tab < log(pba->wpsi_a[0]))
      acc += 3.*(1.+pba->wpsi_w[0])*(log(pba->wpsi_a[0]) - la_tab);
    for (iw = 0; iw < pba->wpsi_n-1; iw++) {
      double x0 = log(pba->wpsi_a[iw]), x1 = log(pba->wpsi_a[iw+1]);
      double lo = fmax(x0, la_tab), hi = x1;
      double wlo;
      if (hi <= lo) continue;
      wlo = pba->wpsi_w[iw] + (pba->wpsi_w[iw+1]-pba->wpsi_w[iw])*(lo-x0)/(x1-x0);
      acc += 3.*0.5*((1.+wlo)+(1.+pba->wpsi_w[iw+1]))*(hi-lo);
    }
    *integral_fld = acc;
    break; }
"""),
])

# ---- 4. table loader in background_init + free in background_free_input ----
patch(f'{SRC}/source/background.c', [
    ("""  /** - assign values to all indices in vectors of background quantities */
  class_call(background_indices(pba),
             pba->error_message,
             pba->error_message);""",
     """  /** - assign values to all indices in vectors of background quantities */
  class_call(background_indices(pba),
             pba->error_message,
             pba->error_message);

  /** - D2 patch: load the (a, w) table for the TAB fluid equation of state */
  if (pba->fluid_equation_of_state == TAB) {
    FILE * ftab;
    int ntab = 0, itab;
    double atmp, wtmp;
    class_test(pba->wpsi_table_file[0] == '\\0',
               pba->error_message,
               "TAB fluid equation of state requires wpsi_table_file");
    ftab = fopen(pba->wpsi_table_file, "r");
    class_test(ftab == NULL,
               pba->error_message,
               "could not open wpsi_table_file '%s'", pba->wpsi_table_file);
    /* line-based parsing: skip comment lines (e.g. a '#' header). A plain
       fscanf loop stops at the header and silently loads zero rows --
       found Dec 2026: the fork ran with w = -1 (pure Lambda psi) instead
       of the tabulated w(a). */
    {
      char linebuf[512];
      ntab = 0;
      while (fgets(linebuf, sizeof(linebuf), ftab) != NULL)
        if (sscanf(linebuf, "%lf %lf", &atmp, &wtmp) == 2) ntab++;
      class_test(ntab < 2,
                 pba->error_message,
                 "wpsi_table_file '%s': only %d data rows parsed", pba->wpsi_table_file, ntab);
      rewind(ftab);
      class_alloc(pba->wpsi_a, ntab*sizeof(double), pba->error_message);
      class_alloc(pba->wpsi_w, ntab*sizeof(double), pba->error_message);
      itab = 0;
      while (itab < ntab && fgets(linebuf, sizeof(linebuf), ftab) != NULL)
        if (sscanf(linebuf, "%lf %lf", &pba->wpsi_a[itab], &pba->wpsi_w[itab]) == 2) itab++;
    }
    fclose(ftab);
    pba->wpsi_n = ntab;
    if (pba->background_verbose > 0)
      printf(" -> TAB: loaded %d rows from wpsi_table_file '%s'\\n", pba->wpsi_n, pba->wpsi_table_file);
  }

  /** - D2 patch: closure correction for the gdm density law. The input
      budget closure counted the unscaled Omega0_cdm, but at runtime
      rho_cdm(a=1) carries the factor T(1) = exp(-eps*(1-exp(-ac^-3))) < 1,
      so the derived Omega0_lambda absorbed a spurious -(1-T(1))*Omega0_cdm.
      Compensate it here (background_init, after all input processing):
      with this correction the runtime budget at a=1 is flat exactly when
      the caller's own budget is flat. Assumes Omega_Lambda is the closure
      variable (not explicitly input). No-op when gdm_eps = 0. */
  if (pba->gdm_eps != 0.) {
    double T1_gdm = exp(-pba->gdm_eps*(1.-exp(-pow(1./pba->gdm_ac,3))));
    pba->Omega0_lambda += pba->Omega0_cdm*(1.-T1_gdm);
    if (pba->background_verbose > 0)
      printf(" -> gdm closure correction: Omega0_lambda = %g\\n", pba->Omega0_lambda);
  }"""),
    ("""int background_free_input(
                          struct background *pba
                          ) {

  int k;
""",
     """int background_free_input(
                          struct background *pba
                          ) {

  int k;

  /* D2 patch: free the TAB w table */
  if (pba->wpsi_a != NULL) free(pba->wpsi_a);
  if (pba->wpsi_w != NULL) free(pba->wpsi_w);
  pba->wpsi_a = NULL;
  pba->wpsi_w = NULL;
  pba->wpsi_n = 0;
"""),
])

print("patch script done")
