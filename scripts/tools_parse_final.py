"""Parse result_final.txt using fixed-width columns (20 chars each)"""
import re, os

base = '/home/project/FilterNet'
path = os.path.join(base, 'result_final.txt')
with open(path) as f:
    content = f.read()

# Models in order: PaiFilter, MixFLinear, DLinear, RLinear, GLinear, FITS, MixLinear
# Table columns after Pred (6 chars): each 20 chars wide
models_7 = ['PaiFilter','MixFLinear','DLinear','RLinear','GLinear','FITS','MixLinear']
pred_lens = [48,96,192,336,720]

# Parse each dataset section
sections = re.split(r'DATASET: (\S+)\n=+\n', content)
results = {}
for i in range(1, len(sections), 2):
    ds = sections[i].strip()
    data = sections[i+1]

    # Parse MSE table
    mse_match = re.search(r'--- MSE.*?\nPred.*?\n-+\n(.*?)(?:\n\n|\nMSE Wins|\n[a-zA-Z])', data, re.DOTALL)
    if mse_match:
        table = mse_match.group(1)
        for line in table.strip().split('\n'):
            if not line.strip(): continue
            pred_str = line[:6].strip()
            if not pred_str.isdigit(): continue
            pl = int(pred_str)
            if pl not in pred_lens: continue

            for j, model in enumerate(models_7):
                start = 6 + j * 20
                end = start + 20
                val_str = line[start:end].strip().replace('**','').strip()
                try:
                    val = float(val_str)
                    key = (ds, model)
                    if key not in results: results[key] = {}
                    if pl not in results[key]: results[key][pl] = [None, None]
                    results[key][pl][0] = val  # MSE
                except: pass

    # Parse MAE table
    mae_match = re.search(r'--- MAE.*?\nPred.*?\n-+\n(.*?)(?:\n\n|\nMSE Wins|\n[a-zA-Z])', data, re.DOTALL)
    if mae_match:
        table = mae_match.group(1)
        for line in table.strip().split('\n'):
            if not line.strip(): continue
            pred_str = line[:6].strip()
            if not pred_str.isdigit(): continue
            pl = int(pred_str)
            if pl not in pred_lens: continue

            for j, model in enumerate(models_7):
                start = 6 + j * 20
                end = start + 20
                val_str = line[start:end].strip().replace('**','').strip()
                try:
                    val = float(val_str)
                    key = (ds, model)
                    if key not in results: results[key] = {}
                    if pl not in results[key]: results[key][pl] = [None, None]
                    results[key][pl][1] = val  # MAE
                except: pass

# Print results
print(f'Parsed {len(results)} model-dataset combinations')
for ds in ['ETTh1','Electricity','Traffic','Weather','Exchange']:
    print(f'\n{ds}:')
    for model in models_7:
        key = (ds, model)
        if key in results:
            print(f'  {model}:', end='')
            for pl in pred_lens:
                if pl in results[key]:
                    mse, mae = results[key][pl]
                    print(f'  {pl}={mse:.4f}/{mae:.4f}', end='')
            print()
        else:
            print(f'  {model}: MISSING')

# Output as Python dict for use in gen_complete.py
print('\n\n# Python dict for gen_complete.py:')
print('FINAL_DATA = {')
for (ds, model), vals in sorted(results.items()):
    print(f'    ({repr(ds)}, {repr(model)}): {{', end='')
    items = []
    for pl in pred_lens:
        if pl in vals:
            mse, mae = vals[pl]
            items.append(f'{pl}:({mse:.6f},{mae:.6f})')
    print(', '.join(items), end='')
    print('},')
print('}')
