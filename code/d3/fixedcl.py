"""FixedCl — a cobaya Theory that serves pre-registered C_ell arrays.

Used by the D3 Stage A pilot to evaluate Planck likelihoods on emulator
C_ell vs true C_ell inside an identical harness (design.md §5, metric (a)).

Design note: cobaya caches theory products keyed on the sampled input
parameters. Mutating a theory's internal state behind cobaya's back would
serve stale spectra. FixedCl therefore takes a sampled parameter
``cl_tag``; spectra are registered under integer tags from the driver,
and calculate() selects the set for the current tag — every tag change
is a genuine parameter change, so cobaya recomputes honestly.
Arrays must be C_ell in muK^2 (FIRAS), indexed by ell (index 0 = ell 0).
NOTE: raw classy.lensed_cl() returns K^2 — multiply by (2.7255e6)^2 =
7.4283e12 before registering (verified against cobaya's classy wrapper,
Dec 17, 2026; getting this wrong silently corrupts every likelihood).
"""
import numpy as np
from cobaya.theory import Theory


class FixedCl(Theory):
    input_params = ["cl_tag"]

    def initialize(self):
        self._registry = {}

    def register(self, tag, tt, te, ee, pp):
        # plik requires spectra to ell = 2508; pilot spectra stop at 2500.
        # Pad by constant extrapolation of the last C_ell value. The SAME
        # padding is applied to true and emulator spectra, so the induced
        # likelihood offset is common-mode in the Delta logL metric.
        def pad(a, n=2509):
            if len(a) >= n:
                return a[:n]
            return np.concatenate([a, np.full(n - len(a), a[-1])])

        tt, te, ee, pp = pad(tt), pad(te), pad(ee), pad(pp)
        bb = np.zeros_like(tt)
        tp = np.zeros_like(tt)
        self._registry[int(tag)] = {"tt": tt, "te": te, "ee": ee,
                                    "bb": bb, "pp": pp, "tp": tp}

    def calculate(self, state, want_derived=True, **params_values_dict):
        tag = int(round(params_values_dict["cl_tag"]))
        state["Cl"] = self._registry[tag]

    def get_Cl(self, ell_factor=False, **kwargs):
        cl = self.current_state["Cl"]
        if ell_factor:
            ell = np.arange(len(cl["tt"]))
            fac = ell * (ell + 1) / (2 * np.pi)
            return {k: (v * fac if k != "pp" else v) for k, v in cl.items()}
        return cl
