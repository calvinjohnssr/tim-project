# v24.4 benchmark results (Phases C/D/E + F/G)

Generated: 2026-12-20T21:20:48+0000

Host: 16 CPUs, 61.8 GiB RAM

## baseline

- YAML: lcdm_baseline_full.yaml (SHA-256 4a56ef9c725f5d8fd3f8a5f573c7efb9b77f6ded2d22edf14bce33b04a38af17)
- Exit status: 0 (success: True)
- Wall: 46.0 s; aggregate CPU: 46.7 s
- Peak RSS (parent-observed, PROCESS-TREE VmHWM sum): 17.91 GiB
- Available memory before/after: 60.7 / 60.7 GiB
- Threads: max observed 3; env {'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1'}
- Versions: {'python': '3.12.3', 'numpy': '2.5.5', 'scipy': '1.18.1', 'cobaya': '3.6.2', 'classy_module_file': '/home/ubuntu/v244/venv-cobaya/lib/python3.12/site-packages/classy/__init__.py', 'classy': 'v3.4.5', 'classy_class': "<class 'classy.classy.Class'>"}
- l_max probe: {'likelihood_attrs': {'planck_2018_lowl.TT.lmax': 29.0, 'act_dr6_cmbonly.PlanckActCut.l_max': 2508.0, 'act_dr6_cmbonly.PlanckActCut.lmax': 2508.0, 'act_dr6_cmbonly.ACTDR6CMBonly.lmax_theory': 9000.0, 'act_dr6_lenslike.ACTDR6LensLike.lmax': 4000.0}, 'theory_params': {}}
- -logpost at reference point: -1128.9370533009328
- Log-likelihoods: {'planck_2018_lowl.TT': -11.73462639311748, 'planck_2018_lowl.EE_sroll2': -194.98256393311814, 'act_dr6_cmbonly.PlanckActCut': -117.99061259694653, 'act_dr6_cmbonly.ACTDR6CMBonly': -97.73571538324255, 'act_dr6_lenslike.ACTDR6LensLike': -11.001905998551024, 'desi_dr2_bao.DESIDR2BAO': -8.669738193276054, 'sn.pantheonplus': -702.2981854330426, 'tdcosmo_2026.TDCOSMO2026': -0.8700769578994987}
- Derived: {'A_s': 2.0989031673191437e-09, 'Omega_m': 0.3082701901015229, 'sigma8': 0.8101590152725625, 'S8': 0.8212500459322852, 'rs_drag': 147.19623546719268, 'theta_s_100': 1.0431525923578888, 'chi2__CMB': 649.4156058463643, 'chi2__SN': 1404.5963708660852}
- Stability flags in stderr: []

## model

- YAML: udo_eft_v24_4_full.yaml (SHA-256 0a1f7e0cbe1995be213e37973a501d1d13ef2a6cb52292ff4645cc4fdfab007a)
- Exit status: 0 (success: True)
- Wall: 88.4 s; aggregate CPU: 89.6 s
- Peak RSS (parent-observed, PROCESS-TREE VmHWM sum): 17.99 GiB
- Available memory before/after: 60.7 / 60.6 GiB
- Threads: max observed 3; env {'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1'}
- Versions: {'python': '3.12.3', 'numpy': '2.5.5', 'scipy': '1.18.1', 'cobaya': '3.6.2', 'classy_module_file': '/home/ubuntu/cloud-package/bridge/classy.py', 'classy': '3.4.0.1', 'classy_class': "<class 'hiclassy._hiclassy.HiClass'>"}
- l_max probe: {'likelihood_attrs': {'planck_2018_lowl.TT.lmax': 29.0, 'act_dr6_cmbonly.PlanckActCut.l_max': 2508.0, 'act_dr6_cmbonly.PlanckActCut.lmax': 2508.0, 'act_dr6_cmbonly.ACTDR6CMBonly.lmax_theory': 9000.0, 'act_dr6_lenslike.ACTDR6LensLike.lmax': 4000.0}, 'theory_params': {}}
- -logpost at reference point: -1177.0396874999483
- Log-likelihoods: {'planck_2018_lowl.TT': -11.774086373553018, 'planck_2018_lowl.EE_sroll2': -194.97680937452606, 'act_dr6_cmbonly.PlanckActCut': -137.55952803100826, 'act_dr6_cmbonly.ACTDR6CMBonly': -135.28117883950728, 'act_dr6_lenslike.ACTDR6LensLike': -11.848922594199843, 'desi_dr2_bao.DESIDR2BAO': -5.555724415379421, 'sn.pantheonplus': -701.3473753553295, 'tdcosmo_2026.TDCOSMO2026': -0.3407514712539602}
- Derived: {'A_s': 2.0989031673191437e-09, 'wa_udo': -0.05400000000000005, 'Omega_m': 0.3046224526235511, 'sigma8': 0.8165529580467997, 'S8': 0.8228197061416079, 'rs_drag': 145.07662755991558, 'theta_s_100': 1.0443882742870483, 'chi2__CMB': 688.6208475581747, 'chi2__SN': 1402.694750710659}
- Stability flags in stderr: []

## Safe-worker planning (section 24)

Formula: N_safe <= floor((M_available - M_reserve) / M_worker_peak); reserve 6.2 GiB. Planning bound only: assumes worker peaks add linearly; shared pages, allocator arenas and fragmentation can break that. Swap is never counted toward suitability.

Reserve resolution: 10% of total RAM = 6.18 GiB vs the 4 GiB floor -> reserve 6.18 GiB (on a 64 GiB host: 6.4 GiB).
Nominal remainder (total - reserve): 55.6 GiB — total RAM minus reserve, BEFORE OS and other consumers (on a 64 GiB host: 57.6 GiB). This is a nominal figure only — the per-configuration N_safe below divides into measured MemAvailable (genuinely available memory), never into the nominal remainder.
Worker-peak basis: M_worker_peak is the PROCESS-TREE VmHWM sum (worker + descendants), not the parent process alone (section 17).

- baseline: N_safe = 3
- model: N_safe = 3

## Scaling probe (Phase F/G)

Attempted: True; combined single-worker peaks 35.90 GiB of 61.8 GiB total.
Concurrent wall 89.3 s vs serial sum 134.4 s; efficiency 0.75; combined peak 35.90 GiB.
