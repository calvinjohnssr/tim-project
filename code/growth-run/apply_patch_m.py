#!/usr/bin/env python3
"""D3 fork extension: Completion M (design.md SS3, FW-M route).

Adds ONE input flag, gdm_M, and ONE term, in the Newtonian-gauge CDM
Euler equation of perturbations.c:

    dy[theta_cdm] += - a_prime_over_a * q * theta_cdm,
    q(a) = -3 * gdm_eps * u * exp(-u),  u = (a/gdm_ac)^3

i.e. the rocket term -H q (theta_A - theta_psi) of D2 Stage 2 /
growth.py with theta_psi = 0, EXACTLY as D2 defined and scored
Completion M (growth.py: "Drag (M): -(q)*((theta_A - theta_psi)/Hc),
theta_psi = 0" -- psi is smooth, c_s^2 = 1). The theta_psi = 0 form is
also the only regular one in this codebase: the fork runs the fluid
in the PPF scheme (use_ppf default), where theta_fld is not a state
variable and its reconstruction rho_plus_p_theta_fld/((1+w) rho_fld)
diverges at psi's phantom crossing (w = -1 at a ~ 0.24) -- the first
version of this patch referenced y[index_pt_theta_fld], which is
unallocated under PPF (index -1), and segfaulted; caught at the
Stage B gates, before any FW-M number was produced.
With gdm_M = 0 (default) the code is bitwise the D2 fork;
with gdm_eps = 0, q = 0 identically, so M == E == stock-CDM
perturbations (Gate i). FW-M evaluations must run with
gauge = newtonian (in synchronous gauge theta_cdm is gauged to zero
by construction and the term has no operand -- the D3 route sets the
gauge explicitly in theory_routes).

Idempotent, in the style of apply_patch.py. Rebuild afterwards with
the fork's build (make classy in class_src via the .venv-f build).
"""
import os

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "class_src")


def patch(path, pairs):
    txt = open(path).read()
    for old, new in pairs:
        if new in txt:
            print(f"  already patched: {path}: {new[:50]!r}...")
            continue
        assert txt.count(old) == 1, \
            f"{path}: count={txt.count(old)} for {old[:70]!r}"
        txt = txt.replace(old, new)
        print(f"  patched {path}: {old[:50]!r}...")
    open(path, "w").write(txt)


patch(f"{SRC}/include/background.h", [
    ("""  double gdm_ac;   /**< D2 patch: exchange scale a_c for the cdm density law */""",
     """  double gdm_ac;   /**< D2 patch: exchange scale a_c for the cdm density law */
  double gdm_M;    /**< D3 patch: Completion-M flag (rocket term in cdm Euler eq) */"""),
])

patch(f"{SRC}/source/input.c", [
    ("""  pba->gdm_eps = 0.;
  pba->gdm_ac = 0.676;""",
     """  pba->gdm_eps = 0.;
  pba->gdm_ac = 0.676;
  pba->gdm_M = 0.;"""),
])

# the gdm_eps/gdm_ac read pair occurs twice in input.c (two read
# passes); add the gdm_M read after BOTH occurrences (replace-all).
_p = f"{SRC}/source/input.c"
_txt = open(_p).read()
_old = """      class_read_double("gdm_eps",pba->gdm_eps);
      class_read_double("gdm_ac",pba->gdm_ac);"""
_new = _old + """
      class_read_double("gdm_M",pba->gdm_M);"""
if _txt.count('class_read_double("gdm_M"') == 0:
    assert _txt.count(_old) == 2, _txt.count(_old)
    open(_p, "w").write(_txt.replace(_old, _new))
    print("  patched input.c gdm_M reads (both passes)")
else:
    print("  already patched: input.c gdm_M reads")

patch(f"{SRC}/source/perturbations.c", [
    ("""        dy[pv->index_pt_theta_cdm] = - a_prime_over_a*y[pv->index_pt_theta_cdm] + metric_euler; /* cdm velocity */""",
     """        dy[pv->index_pt_theta_cdm] = - a_prime_over_a*y[pv->index_pt_theta_cdm] + metric_euler; /* cdm velocity */

        if (pba->gdm_M != 0.) {
          /* D3 patch: Completion M rocket term -H q theta_A with
             theta_psi = 0, exactly as D2 defined/scored it (growth.py);
             q = -3 eps u exp(-u), u = (a/gdm_ac)^3 (D2 Stage 2) */
          double u_gdm = pow(a/pba->gdm_ac,3);
          double q_gdm = -3.*pba->gdm_eps*u_gdm*exp(-u_gdm);
          dy[pv->index_pt_theta_cdm] += - a_prime_over_a * q_gdm * y[pv->index_pt_theta_cdm];
        }"""),
])
print("apply_patch_m: done")
