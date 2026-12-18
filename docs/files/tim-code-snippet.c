// Old analytic factor:
// factor = exp(-pba->gdm_eps * (1.0 - exp(-pow(a / pba->gdm_ac, 3))));

// New phase-boundary table lookup (linear/spline interpolation in a):
factor = interpolate_rhoA_ratio(pba, a);
