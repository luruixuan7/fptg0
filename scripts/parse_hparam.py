# -*- coding: utf-8 -*-
"""Parse log_hparam.txt -> hparam.json (run on server)."""
import re, json

LOG = '/home/project/mixf1/log_hparam.txt'
out = {}
cur = None
pat_test = re.compile(r'testing : (ECL|Solar|Traffic)_(D[0-9]|FR[0-9]+)_336_(96|336)_')
pat_mse = re.compile(r'mse:([0-9.]+)')
with open(LOG, encoding='utf-8', errors='replace') as f:
    for line in f:
        m = pat_test.search(line)
        if m:
            ds, var, pl = m.group(1), m.group(2), int(m.group(3))
            cur = f'{ds}_{var}_{pl}'
            continue
        if cur and 'mse:' in line:
            mm = pat_mse.search(line)
            if mm:
                out[cur] = float(mm.group(1))
                cur = None
with open('/tmp/hparam.json', 'w') as f:
    json.dump(out, f, indent=2)
print('parsed', len(out), 'variants')
for k in sorted(out):
    print(k, out[k])
