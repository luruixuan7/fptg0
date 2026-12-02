"""Generate complete contrast result files from reliable sources.
Sources:
  - Per-model result files: ETTh1, Electricity, Traffic, Weather, Exchange (simple pred/mse/mae format)
  - Log files: Solar, PEMS-BAY, ETTh2, ETTm1, ETTm2, PEMS03
"""
import re, os
from datetime import datetime

base = '/home/project/FilterNet'
models_7 = ['MixFLinear','PaiFilter','DLinear','RLinear','GLinear','FITS','MixLinear']
pred_lens = [48,96,192,336,720]
datasets = {}

def parse_per_model_file(fname, ds_name, model_name):
    """Parse a simple per-model result file: 'Pred   MSE   MAE' format"""
    path = os.path.join(base, fname)
    if not os.path.exists(path): return
    with open(path) as f:
        content = f.read()
    pattern = rf'RESULTS: {model_name} - {ds_name}\s*\n=+\s*\n\s*\n(.*?)(?:\n=+|\n\n|\Z)'
    m = re.search(pattern, content, re.DOTALL)
    if not m:
        # Try without the === line
        pattern2 = rf'RESULTS: {model_name} - {ds_name}\s*\n=+\s*\n\s*\nPred.*?\n-+\n(.*?)(?:\n\n|\n=|\Z)'
        m = re.search(pattern2, content, re.DOTALL)
    if m:
        for line in m.group(1).strip().split('\n'):
            parts = line.split()
            if len(parts) >= 3:
                try:
                    pl = int(parts[0])
                    mse = float(parts[1])
                    mae = float(parts[2])
                    if pl in pred_lens:
                        datasets[(ds_name, model_name)] = datasets.get((ds_name, model_name), {})
                        datasets[(ds_name, model_name)][pl] = (mse, mae)
                except: pass

def parse_log_file(fname, ds_name, model_order):
    """Parse a log file with 'mse:...' lines (35 lines = 7 models x 5 pred_lens)"""
    path = os.path.join(base, fname)
    if not os.path.exists(path): return
    with open(path) as f:
        lines = [l for l in f if 'mse:' in l]
    for i, line in enumerate(lines):
        m = re.search(r'mse:([\d.]+), mae:([\d.]+)', line)
        if m:
            model_idx = i // 5
            pred_idx = i % 5
            if model_idx < len(model_order):
                key = (ds_name, model_order[model_idx])
                if key not in datasets: datasets[key] = {}
                datasets[key][pred_lens[pred_idx]] = (float(m.group(1)), float(m.group(2)))

def parse_pems03_log(fname):
    """Parse PEMS03 log with RESULT: lines"""
    path = os.path.join(base, fname)
    if not os.path.exists(path): return
    with open(path) as f:
        lines = [l for l in f if 'RESULT:' in l]
    for i, line in enumerate(lines):
        m = re.search(r'MSE=([\d.]+) MAE=([\d.]+)', line)
        if m:
            model_idx = i // 5
            pred_idx = i % 5
            if model_idx < len(models_7):
                key = ('PEMS03', models_7[model_idx])
                if key not in datasets: datasets[key] = {}
                datasets[key][pred_lens[pred_idx]] = (float(m.group(1)), float(m.group(2)))

# ===== Collect data =====

def parse_final_fixed_width():
    """Parse result_final.txt using fixed-width columns (20 chars each). Reliable."""
    path = os.path.join(base, 'result_final.txt')
    if not os.path.exists(path): return
    with open(path) as f:
        content = f.read()

    # Models in order: PaiFilter, MixFLinear, DLinear, RLinear, GLinear, FITS, MixLinear
    col_models = ['PaiFilter','MixFLinear','DLinear','RLinear','GLinear','FITS','MixLinear']

    sections = re.split(r'DATASET: (\S+)\n=+\n', content)
    for i in range(1, len(sections), 2):
        ds = sections[i].strip()
        data = sections[i+1]

        for metric, mi in [('MSE',0),('MAE',1)]:
            table = re.search(rf'--- {metric}.*?\nPred.*?\n-+\n(.*?)(?:\n\n|\n[a-zA-Z])', data, re.DOTALL)
            if not table: continue
            for line in table.group(1).strip().split('\n'):
                pred_str = line[:6].strip()
                if not pred_str.isdigit(): continue
                pl = int(pred_str)
                if pl not in pred_lens: continue
                for j, model in enumerate(col_models):
                    start = 6 + j * 20
                    end = start + 20
                    val_str = line[start:end].strip().replace('**','').strip()
                    try:
                        val = float(val_str)
                        key = (ds, model)
                        if key not in datasets: datasets[key] = {}
                        if pl not in datasets[key]: datasets[key][pl] = [None, None]
                        datasets[key][pl][mi] = val
                    except: pass

# ===== Collect data =====

# 1. Original 5 datasets (fixed-width parsing, reliable)
parse_final_fixed_width()

# 2. New datasets from log files
for fname, ds_name in [
    ('log_solar.txt', 'Solar'),
    ('log_pemsbay.txt', 'PEMS-BAY'),
    ('log_etth2.txt', 'ETTh2'),
    ('log_ettm1.txt', 'ETTm1'),
    ('log_ettm2.txt', 'ETTm2'),
]:
    parse_log_file(fname, ds_name, models_7)

# 3. PEMS03 from its log
parse_pems03_log('log_pems03.txt')

print(f'Collected {len(datasets)} model-dataset combinations')
all_check_ds = ['ETTh1','Electricity','Traffic','Weather','Exchange','PEMS03','Solar','PEMS-BAY','ETTh2','ETTm1','ETTm2']
for ds in all_check_ds:
    for m in models_7:
        key = (ds, m)
        if key in datasets:
            n = len(datasets[key])
            if n < 5:
                print(f'  WARNING: {ds} {m} only {n}/5 pred_lens')
        else:
            print(f'  MISSING: {ds} {m}')

# ===== Write per-model result files =====
all_ds_order = ['ETTh1','ETTh2','ETTm1','ETTm2','Electricity','Traffic','Weather','Exchange','PEMS03','Solar','PEMS-BAY']

for model in models_7:
    model_datasets = sorted([ds for (ds,m) in datasets if m == model],
                            key=lambda x: all_ds_order.index(x) if x in all_ds_order else 99)
    if not model_datasets:
        print(f'WARNING: No data for {model}')
        continue

    fname = f'result_{model}.txt'
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(os.path.join(base, fname), 'w') as f:
        f.write('=' * 100 + '\n')
        f.write(f'{model} Experiment Results\n')
        f.write(f'Input L=336, lr=0.001, epochs=15, patience=5\n')
        f.write(f'Date: {now}\n')
        f.write('=' * 100 + '\n\n')

        for ds in all_ds_order:
            if ds not in model_datasets: continue
            f.write('=' * 100 + '\n')
            f.write(f'RESULTS: {model} - {ds}\n')
            f.write('=' * 100 + '\n\n')
            f.write(f'{"Pred":<6s} {"MSE":<18s} {"MAE":<18s}\n')
            f.write('-' * 42 + '\n')
            key = (ds, model)
            for pl in pred_lens:
                if pl in datasets[key]:
                    mse, mae = datasets[key][pl]
                    f.write(f'{pl:<6d} {mse:<18.6f} {mae:<18.6f}\n')
            f.write('\n')

    print(f'Written: {fname} ({len(model_datasets)} datasets)')

# ===== Write comprehensive comparison =====
enc_ins = {'ETTh1':7,'ETTh2':7,'ETTm1':7,'ETTm2':7,'Electricity':321,'Traffic':862,'Weather':21,'Exchange':8,'PEMS03':358,'Solar':137,'PEMS-BAY':325}

mse_wins = {m:0 for m in models_7}
mae_wins = {m:0 for m in models_7}

with open(os.path.join(base, 'result_contrast_complete.txt'), 'w') as f:
    sep = '=' * 160
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    f.write(sep + '\n')
    f.write('COMPLETE CONTRAST BENCHMARK: 7 Models x 11 Datasets x 5 Pred_lens\n')
    f.write(f'Input L=336, lr=0.001, epochs=15\n')
    f.write(f'Date: {now}\n')
    f.write(sep + '\n\n')

    for ds in all_ds_order:
        ch = enc_ins.get(ds, '?')
        f.write(sep + '\n')
        f.write(f'DATASET: {ds} (channels={ch})\n')
        f.write(sep + '\n\n')

        for metric, mi in [('MSE',0),('MAE',1)]:
            f.write(f'--- {metric} (BEST = **) ---\n\n')
            header = f'{"Pred":<6s}'
            for m in models_7:
                header += f' {m:<20s}'
            f.write(header + '\n')
            f.write('-' * len(header) + '\n')

            for pl in pred_lens:
                row = f'{pl:<6d}'
                best_val = float('inf')
                best_m = ''
                vals = {}
                for m in models_7:
                    key = (ds, m)
                    if key in datasets and pl in datasets[key]:
                        v = datasets[key][pl][mi]
                        vals[m] = v
                        if v < best_val:
                            best_val = v
                            best_m = m
                for m in models_7:
                    if m in vals:
                        marker = '**' if m == best_m else '  '
                        row += f' {marker}{vals[m]:<18.6f}'
                    else:
                        row += f' {"-":>20s}'
                f.write(row + '\n')
                if metric == 'MSE' and len(vals) == 7:
                    for m in models_7:
                        if m in vals and abs(vals[m] - best_val) < 1e-10:
                            mse_wins[m] += 1
            f.write('\n')

            # Also track MAE wins
            if metric == 'MAE':
                for pl in pred_lens:
                    best_val = float('inf')
                    vals = {}
                    for m in models_7:
                        key = (ds, m)
                        if key in datasets and pl in datasets[key]:
                            v = datasets[key][pl][1]
                            vals[m] = v
                            if v < best_val: best_val = v
                    if len(vals) == 7:
                        for m in models_7:
                            if m in vals and abs(vals[m] - best_val) < 1e-10:
                                mae_wins[m] += 1

    total = len(all_ds_order) * 5
    f.write(sep + '\n')
    f.write(f'MSE WINS (out of {total}):\n')
    for m in sorted(mse_wins, key=mse_wins.get, reverse=True):
        f.write(f'  {m:<15s}: {mse_wins[m]:2d}\n')
    f.write(f'\nMAE WINS:\n')
    for m in sorted(mae_wins, key=mae_wins.get, reverse=True):
        f.write(f'  {m:<15s}: {mae_wins[m]:2d}\n')

print(f'\nWritten: result_contrast_complete.txt')
print(f'MSE wins: {mse_wins}')
print(f'MAE wins: {mae_wins}')
print('Done!')
