from cobaya.model import get_model
PP = '/home/hatch/workspace/tim-project/growth-run/cobaya_packages'
info = {
 'params': {'omega_b': 0.02236, 'omega_cdm': 0.1200, 'h': 0.674,
            'A_s': 2.09897e-9, 'n_s': 0.9649, 'tau_reio': 0.054,
            'A_planck': 1.0},
 'theory': {'classy': {'extra_args': {'output': 'tCl,lCl', 'lensing': 'yes',
                                      'non linear': 'halofit'}}},
 'likelihood': {'planck_2018_highl_plik.TTTEEE_lite': None,
                'planck_2018_lowl.TT': None,
                'planck_2018_lowl.EE': None},
 'packages_path': PP,
}
model = get_model(info)
loglikes, derived = model.loglikes({})
print("TOTAL chi2 =", -2*sum(loglikes))
for (k, v) in zip(model.likelihood, loglikes):
    print(f"  {k}: chi2 = {-2*v:.2f}")
