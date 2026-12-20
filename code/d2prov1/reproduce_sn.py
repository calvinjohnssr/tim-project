#!/usr/bin/env python3
"""CG-D2-002 / D2-PROV-1 step-7 control, pulled forward unchanged:
reproduce the filed Stage-5 chi2 blocks at the filed base-mode MAP
points using ONLY the operative code and its inline constants
(growth-run/code/stage5.py imported as-is). No source data, no
covariance alternative, no correction, nothing re-scored.
"""
import json
import sys

sys.path.insert(0, '/home/hatch/workspace/tim-project/growth-run/code')
import stage5  # noqa: E402  (module-level constants only; main() not run)

RES = '/home/hatch/workspace/tim-project/growth-run/results'
out = {}
for model in ['lcdm', 'cpl', 'fwE', 'fwM']:
    filed = json.load(open(f'{RES}/stage5_{model}_base.json'))
    p = filed['theta_map']
    blocks = stage5.chi2_blocks(model, p)
    row = {}
    for k in ['BAO', 'SN', 'RSD', 'S8']:
        row[k] = dict(filed=filed['chi2_blocks_map'][k], recomputed=blocks[k],
                      diff=blocks[k] - filed['chi2_blocks_map'][k])
    tot_f = filed['chi2_map']
    tot_r = sum(blocks[k] for k in ['BAO', 'SN', 'RSD', 'S8'])
    row['TOTAL'] = dict(filed=tot_f, recomputed=tot_r, diff=tot_r - tot_f)
    out[model] = row
    print(f"== {model}  MAP={ {k: round(v, 6) for k, v in p.items()} }")
    for k, r in row.items():
        print(f"   {k:5s} filed={r['filed']:.10f} recomputed="
              f"{r['recomputed']:.10f} diff={r['diff']:+.2e}")

with open('/home/hatch/workspace/tim-project/d2prov1/output/'
          'reproduce_sn_results.json', 'w') as f:
    json.dump(out, f, indent=1)
print('wrote d2prov1/output/reproduce_sn_results.json')
