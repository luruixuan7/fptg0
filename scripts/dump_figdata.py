# -*- coding: utf-8 -*-
"""Dump figure-drawing arrays to JSON (run on server). Same computation as analysis_supp.py."""
import json, os
import numpy as np
import pandas as pd

DATA = '/home/project/mixf1/dataset'
OUT = {'fig2': None, 'fig5': None, 'fig6': None, 'fig4': None}
L = 336

def load(ds):
    df = pd.read_csv(os.path.join(DATA, ds + '.csv'))
    if 'date' in df.columns:
        df = df.drop(columns=['date'])
    return df.values.astype(np.float32)

def low10_ratio(spec):
    cut = int(len(spec) * 0.1)
    return float(spec[:cut].sum() / (spec.sum() + 1e-10))

# ---- Fig 2: 11 dataset normalized spectra ----
datasets = ['ETTh1','ETTh2','ETTm1','ETTm2','weather','electricity','traffic','solar','exchange_rate','PEMS03','PEMS-BAY']
fig2 = {}
for ds in datasets:
    data = load(ds)
    spec_sum, count = None, 0
    step = max(1, (len(data) - L) // 500)
    for i in range(0, len(data) - L, step):
        wf = np.fft.rfft(data[i:i+L], axis=0)
        mag = np.abs(wf).mean(axis=1)
        if spec_sum is None:
            spec_sum = mag
        else:
            spec_sum += mag
        count += 1
    avg_spec = spec_sum / count
    norm = avg_spec / (avg_spec.max() + 1e-10)
    fig2[ds] = [round(float(x), 6) for x in norm]
with open('/tmp/fig2_curves.json', 'w') as f:
    json.dump(fig2, f)
print('fig2 saved', {k: len(v) for k, v in fig2.items()})

# ---- Fig 5/6: heterogeneity ----
multi = {'weather': 21, 'electricity': 321, 'traffic': 862}
fig5, fig6 = {}, {}
for ds, n_ch in multi.items():
    data = load(ds)
    ratios = []
    for ch in range(n_ch):
        chd = data[:, ch]
        spec_sum, count = None, 0
        step = max(1, (len(chd) - L) // 300)
        for i in range(0, len(chd) - L, step):
            wf = np.fft.rfft(chd[i:i+L])
            if spec_sum is None:
                spec_sum = np.abs(wf)
            else:
                spec_sum += np.abs(wf)
            count += 1
        ratios.append(low10_ratio(spec_sum / count))
    ratios = np.array(ratios)
    hi, lo = int(np.argmax(ratios)), int(np.argmin(ratios))
    def ser_slice(chi):
        return [round(float(x), 4) for x in data[:2000, chi]]
    def spectrum60(chi):
        sp = np.abs(np.fft.rfft(data[:2000, chi]))
        sp = sp / (sp.max() + 1e-10)
        return [round(float(x), 6) for x in sp[:60]]
    fig5[ds] = {
        'ratios': [round(float(x), 5) for x in ratios],
        'hi_ch': hi, 'lo_ch': lo,
        'hi_series': ser_slice(hi), 'lo_series': ser_slice(lo),
        'hi_spectrum': spectrum60(hi), 'lo_spectrum': spectrum60(lo),
    }
    if ds == 'weather':
        fig6 = {'ratios': fig5[ds]['ratios'], 'hi_ch': hi, 'lo_ch': lo,
                'hi_series': ser_slice(hi), 'lo_series': ser_slice(lo),
                'hi_spectrum': spectrum60(hi), 'lo_spectrum': spectrum60(lo)}
with open('/tmp/fig5_data.json', 'w') as f:
    json.dump(fig5, f)
with open('/tmp/fig6_data.json', 'w') as f:
    json.dump(fig6, f)
print('fig5/fig6 saved', {k: (v['hi_ch'], v['lo_ch']) for k, v in fig5.items()})

# ---- Fig 4: drift for 3 datasets ----
fig4 = {}
for ds in ['ETTh1', 'ETTm1', 'electricity']:
    data = load(ds)
    ch0 = data[:, 0]
    seg_len = len(ch0) // 15
    seg_spectra, seg_ratios, seg_peaks = [], [], []
    for s in range(15):
        seg = ch0[s*seg_len:(s+1)*seg_len]
        spec = np.abs(np.fft.rfft(seg))
        seg_spectra.append([round(float(x), 6) for x in (spec / (spec.max() + 1e-10))[:80]])
        seg_ratios.append(round(low10_ratio(spec), 5))
        seg_peaks.append(int(np.argmax(spec)))
    fig4[ds] = {'spectra': seg_spectra, 'ratios': seg_ratios, 'peaks': seg_peaks}
with open('/tmp/fig4_data.json', 'w') as f:
    json.dump(fig4, f)
print('fig4 saved', {k: len(v['spectra']) for k, v in fig4.items()})
print('ALL DUMPED')
