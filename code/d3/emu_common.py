"""D3 shared emulator utilities: plik_lite-stack logL evaluation of
arbitrary Cl sets via the validated FixedCl harness (pilot SS2: harness
reproduces classy-theory cobaya logL to |d| <= 0.07). Stack labelled
"nuisance-marginalised plik (plik_lite)" in all products (Alt B).
A_planck fixed = 1.0 (frozen convention)."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PP = "/home/hatch/workspace/tim-project/growth-run/cobaya_packages"


def make_logl_evaluator():
    from cobaya.model import get_model
    info = {"params": {"A_planck": 1.0,
                       "cl_tag": {"prior": {"min": -0.5, "max": 1e9 + 0.5},
                                  "ref": 0.0}},
            "theory": {"fixedcl": {"python_path": HERE}},
            "likelihood": {"planck_2018_highl_plik.TTTEEE_lite": None,
                           "planck_2018_lowl.TT": None,
                           "planck_2018_lowl.EE": None},
            "packages_path": PP}
    model = get_model(info)
    theory = model.theory["fixedcl"]
    counter = [0]

    def logl(cl):
        # ring-buffer tags: the registry stays bounded in long
        # (dynesty) runs; each call's tag differs from the previous
        # one, so cobaya recomputes honestly every call.
        tag = counter[0] % 4096
        counter[0] += 1
        theory.register(tag, cl["tt"], cl["te"], cl["ee"], cl["pp"])
        ll, _ = model.loglikes({"cl_tag": float(tag)})
        return float(sum(ll))

    return logl


def dl_matrix(cls_list, ell_min=2, lmax=2508):
    """D_ell rows for tt/te/ee, ell = ell_min..lmax (spectra stored to
    lmax already; index = ell)."""
    rows = []
    for c in cls_list:
        ell = np.arange(ell_min, lmax + 1)
        fac = ell * (ell + 1) / (2 * np.pi)
        rows.append(np.concatenate(
            [fac * c["tt"][ell_min:lmax + 1],
             fac * c["te"][ell_min:lmax + 1],
             fac * c["ee"][ell_min:lmax + 1]]))
    return np.array(rows), np.arange(ell_min, lmax + 1)
