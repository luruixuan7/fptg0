# -*- coding: utf-8 -*-
"""Extract raw data for redrawing Fig3 (drift) and Fig4 (heterogeneity).
Outputs /tmp/fptg_vizdata.json  (also copied to /home/project/mixf1/analysis_viz/)
"""
import json
import os
import numpy as np
import pandas as pd

DATA = '/home/project/mixf1/dataset'
OUT = '/home/project/mixf1/analysis_viz'
L = 336

def load(ds):
    df = pd.read_csv(os.path.join(DATA, ds + '.csv'))
    if 'date' in df.columns:
        df = df.drop(columns=['date'])
    return df.values.astype(np.float32)

def low10_ratio(spec):
    cut = int(len(spec) * 0.1)
    return float(spec[:cut].sum() / (spec.sum() + 1e-10))

result = {}

# ---------- Exp3: temporal spectral drift (ETTh1, ETTm1, electricity) ----------
print('=== Exp3 drift ===')
result['drift'] = {}
for ds in ['ETTh1', 'ETTm1', 'electricity']:
    data = load(ds)
    ch0 = data[:, 0]
    seg_len = len(ch0) // 15
    seg_spectra, seg_ratios, seg_peaks = [], [], []
    for s in range(15):
        seg = ch0[s * seg_len:(s + 1) * seg_len]
        spec = np.abs(np.fft.rfft(seg))
        norm = spec / (spec.max() + 1e-10)
        seg_spectra.append(np.round(norm[:80], 5).tolist())   # first 80 bins, as in the paper figure
        seg_ratios.append(round(low10_ratio(spec), 4))
        seg_peaks.append(int(np.argmax(spec)))
    result['drift'][ds] = {
        'seg_spectra': seg_spectra,
        'seg_ratios': seg_ratios,
        'seg_peaks': seg_peaks,
    }
    print(ds, 'ratios', seg_ratios, 'peaks', seg_peaks)

# ---------- Exp2: per-channel heterogeneity ----------
print('=== Exp2 heterogeneity ===')
result['hetero'] = {}
for ds, n_ch in {'weather': 21, 'electricity': 321, 'traffic': 862}.items():
    data = load(ds)
    ratios = []
    for ch in range(n_ch):
        chd = data[:, ch]
        spec_sum, count = None, 0
        step = max(1, (len(chd) - L) // 300)
        for i in range(0, len(chd) - L, step):
            wf = np.abs(np.fft.rfft(chd[i:i + L]))
            spec_sum = wf if spec_sum is None else spec_sum + wf
            count += 1
        ratios.append(low10_ratio(spec_sum / count))
    ratios = np.array(ratios)
    hi, lo = int(np.argmax(ratios)), int(np.argmin(ratios))
    def channel_spectrum(ch):
        chd = data[:, ch]
        spec_sum, count = None, 0
        step = max(1, (len(chd) - L) // 300)
        for i in range(0, len(chd) - L, step):
            wf = np.abs(np.fft.rfft(chd[i:i + L]))
            spec_sum = wf if spec_sum is None else spec_sum + wf
            count += 1
        sp = spec_sum / count
        return np.round(sp[:60] / (sp.max() + 1e-10), 5).tolist()
    result['hetero'][ds] = {
        'n_ch': n_ch,
        'ratios': np.round(ratios, 4).tolist(),
        'mean': round(float(ratios.mean()), 4),
        'std': round(float(ratios.std()), 4),
        'hi_ch': hi, 'lo_ch': lo,
        'hi_ratio': round(float(ratios[hi]), 4), 'lo_ratio': round(float(ratios[lo]), 4),
        'ts_hi': np.round(data[:2000, hi].astype(np.float64), 4).tolist(),
        'ts_lo': np.round(data[:2000, lo].astype(np.float64), 4).tolist(),
        'spec_hi': channel_spectrum(hi),
        'spec_lo': channel_spectrum(lo),
    }
    print(ds, 'hi', hi, round(float(ratios[hi]), 4), 'lo', lo, round(float(ratios[lo]), 4),
          'mean', round(float(ratios.mean()), 4), 'std', round(float(ratios.std()), 4))

with open('/tmp/fptg_vizdata.json', 'w') as f:
    json.dump(result, f)
print('saved /tmp/fptg_vizdata.json')
