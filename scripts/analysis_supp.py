# -*- coding: utf-8 -*-
"""Canonical supplementary analyses for FPTG-Net Methodology (single data source, single run).
Exp1: 11-dataset spectral comparison (log-scale figure + table)
Exp2: per-channel low-frequency energy ratio heterogeneity (3 combined figures + weather detail + table)
Exp3: temporal spectral drift (3 figures + table)
Data: /home/project/mixf1/dataset/*.csv
"""
import json
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import rcParams

rcParams['font.family'] = 'DejaVu Sans'

DATA = '/home/project/mixf1/dataset'
OUT = '/home/project/mixf1/analysis_viz'
os.makedirs(OUT, exist_ok=True)

L = 336
N_BINS = L // 2 + 1  # 169

def load(ds):
    df = pd.read_csv(os.path.join(DATA, ds + '.csv'))
    if 'date' in df.columns:
        df = df.drop(columns=['date'])
    return df.values.astype(np.float32)

def low10_ratio(spec):
    """Fraction of spectral energy in the lowest 10% of frequency bins."""
    cut = int(len(spec) * 0.1)
    return float(spec[:cut].sum() / (spec.sum() + 1e-10))

def norm_entropy(spec):
    """Spectral entropy in [0,1] over a probability-normalized spectrum; lower = more concentrated."""
    p = spec / (spec.sum() + 1e-10) + 1e-12
    return float(-np.sum(p * np.log(p)) / np.log(len(p)))

# ===================== Exp 1 =====================
print('=== Exp 1: spectral comparison ===')
datasets = ['ETTh1','ETTh2','ETTm1','ETTm2','weather','electricity','traffic','solar','exchange_rate','PEMS03','PEMS-BAY']
groups = {
    'ETTh1':'ETT','ETTh2':'ETT','ETTm1':'ETT','ETTm2':'ETT',
    'electricity':'power','traffic':'power',
    'weather':'green','solar':'green',
    'exchange_rate':'exchange',
    'PEMS03':'pems','PEMS-BAY':'pems'}
group_colors = {'ETT': plt.cm.Blues, 'power': plt.cm.Reds, 'green': plt.cm.Greens,
                'exchange': plt.cm.Oranges, 'pems': plt.cm.Purples}

exp1 = {}
fig, ax = plt.subplots(figsize=(20, 11))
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
    exp1[ds] = {
        'low10_ratio': round(low10_ratio(avg_spec), 4),
        'peak_bin': int(np.argmax(avg_spec)) + 1,
        'spectral_entropy': round(norm_entropy(norm), 4),
    }
    grp = groups[ds]
    cmap = group_colors[grp]
    grp_ds = [d for d in datasets if groups[d] == grp]
    color = cmap(0.3 + 0.7 * (grp_ds.index(ds) + 1) / len(grp_ds))
    ax.plot(np.maximum(norm, 1e-4), color=color, linewidth=1.5, label=ds, alpha=0.85)
ax.set_yscale('log')
ax.set_xlabel('Frequency Bin Index (0 ~ L/2)', fontsize=13)
ax.set_ylabel('Normalized Magnitude (log scale)', fontsize=13)
ax.set_title('Average Frequency Spectrum Comparison (L=336)', fontsize=15)
ax.legend(loc='upper right', fontsize=10, ncol=2)
ax.set_xlim(0, L // 2)
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'exp1_spectrum_log.png'), dpi=200)
plt.close()
with open(os.path.join(OUT, 'exp1_data.json'), 'w') as f:
    json.dump(exp1, f, indent=2)
print('exp1 done:', json.dumps(exp1, ensure_ascii=False))

# ===================== Exp 2 =====================
print('=== Exp 2: channel heterogeneity ===')
multi = {'weather': 21, 'electricity': 321, 'traffic': 862}
exp2 = {}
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
        avg_spec = spec_sum / count
        ratios.append(low10_ratio(avg_spec))
    ratios = np.array(ratios)
    exp2[ds] = {
        'n_ch': n_ch,
        'mean': round(float(ratios.mean()), 4),
        'std': round(float(ratios.std()), 4),
        'range': round(float(ratios.max() - ratios.min()), 4),
        'min_ch': int(np.argmin(ratios)),
        'max_ch': int(np.argmax(ratios)),
        'min_val': round(float(ratios.min()), 4),
        'max_val': round(float(ratios.max()), 4),
    }
    hi, lo = int(np.argmax(ratios)), int(np.argmin(ratios))
    # combined figure: left histogram; right: highest (top) / lowest (bottom) time series + spectrum
    fig = plt.figure(figsize=(16, 6))
    gs = fig.add_gridspec(2, 3, width_ratios=[1, 1.2, 1.2])
    ax_hist = fig.add_subplot(gs[:, 0])
    ax_hist.hist(ratios, bins=min(30, n_ch // 4), color='steelblue', edgecolor='white', alpha=0.85)
    ax_hist.axvline(ratios.mean(), color='red', linestyle='--', label=f'Mean={ratios.mean():.3f}, Std={ratios.std():.3f}')
    ax_hist.set_xlabel('Low-Frequency Energy Ratio')
    ax_hist.set_ylabel('Number of Channels')
    ax_hist.set_title(f'{ds} ({n_ch} channels): Low-Freq Energy Distribution', fontsize=11)
    ax_hist.legend(fontsize=8)
    for row, (chi, lab) in enumerate([(hi, 'Highest'), (lo, 'Lowest')]):
        ax_ts = fig.add_subplot(gs[row, 1])
        ax_ts.plot(data[:2000, chi], linewidth=0.7, color='steelblue')
        ax_ts.set_title(f'Ch{chi} ({lab} ratio={ratios[chi]:.3f}): Time Series', fontsize=10)
        ax_sp = fig.add_subplot(gs[row, 2])
        sp = np.abs(np.fft.rfft(data[:2000, chi]))
        ax_sp.plot(sp / (sp.max() + 1e-10), linewidth=1.0, color='darkorange')
        ax_sp.set_xlim(0, 60)
        ax_sp.set_title(f'Ch{chi}: Spectrum (0-60 bins)', fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, f'exp2_{ds}.png'), dpi=200)
    plt.close()
    print(f'exp2 {ds}:', json.dumps(exp2[ds], ensure_ascii=False))

# weather detail (4 rows)
data = load('weather')
ratios_w = []
for ch in range(21):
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
    ratios_w.append(low10_ratio(spec_sum / count))
ratios_w = np.array(ratios_w)
hi, lo = int(np.argmax(ratios_w)), int(np.argmin(ratios_w))
exp2['weather_detail'] = {'high_ch': hi, 'high_ratio': round(float(ratios_w[hi]), 4),
                          'low_ch': lo, 'low_ratio': round(float(ratios_w[lo]), 4)}
fig, axes = plt.subplots(4, 1, figsize=(16, 10))
axes[0].plot(data[:2000, hi], linewidth=0.8, color='steelblue')
axes[0].set_title(f'Weather Ch{hi}: High Periodic (Ratio={ratios_w[hi]:.3f})', fontsize=11)
axes[1].plot(data[:2000, lo], linewidth=0.8, color='darkorange')
axes[1].set_title(f'Weather Ch{lo}: Low Periodic (Ratio={ratios_w[lo]:.3f})', fontsize=11)
sp_h = np.abs(np.fft.rfft(data[:2000, hi])); sp_l = np.abs(np.fft.rfft(data[:2000, lo]))
sp_h = sp_h / (sp_h.max() + 1e-10); sp_l = sp_l / (sp_l.max() + 1e-10)
axes[2].plot(sp_h, linewidth=1.2, color='steelblue', label=f'Ch{hi} (High)')
axes[2].plot(sp_l, linewidth=1.2, color='darkorange', label=f'Ch{lo} (Low)')
axes[2].set_xlim(0, 60); axes[2].legend(fontsize=9)
axes[2].set_title('Spectrum Comparison (0-60 bins)', fontsize=11)
axes[3].bar(range(21), ratios_w, color='gray', alpha=0.7)
axes[3].set_xlabel('Channel Index'); axes[3].set_ylabel('Low-Freq Energy Ratio')
axes[3].set_title('All Channels Low-Freq Energy Ratio', fontsize=11)
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'exp2_weather_detail.png'), dpi=200)
plt.close()
with open(os.path.join(OUT, 'exp2_data.json'), 'w') as f:
    json.dump(exp2, f, indent=2)
print('exp2 weather_detail:', json.dumps(exp2['weather_detail'], ensure_ascii=False))

# ===================== Exp 3 =====================
print('=== Exp 3: spectral drift ===')
exp3 = {}
for ds in datasets:
    data = load(ds)
    ch0 = data[:, 0]
    seg_len = len(ch0) // 15
    seg_ratios, seg_peaks, seg_spectra = [], [], []
    for s in range(15):
        seg = ch0[s*seg_len:(s+1)*seg_len]
        spec = np.abs(np.fft.rfft(seg))
        seg_spectra.append(spec / (spec.max() + 1e-10))
        seg_ratios.append(low10_ratio(spec))
        seg_peaks.append(int(np.argmax(spec)))
    r = np.array(seg_ratios)
    exp3[ds] = {
        'low_ratio_mean': round(float(r.mean()), 4),
        'low_ratio_std': round(float(r.std()), 4),
        'low_ratio_min': round(float(r.min()), 4),
        'low_ratio_max': round(float(r.max()), 4),
        'low_ratio_range': round(float(r.max() - r.min()), 4),
        'peak_shift_range': int(max(seg_peaks) - min(seg_peaks)),
        'peak_bins': seg_peaks,
    }
    if ds in ('ETTh1', 'ETTm1', 'electricity'):
        fig = plt.figure(figsize=(15, 11))
        gs = fig.add_gridspec(1, 2, width_ratios=[1.4, 1])
        axl = fig.add_subplot(gs[0, 0])
        cmap = plt.cm.viridis
        for s in range(15):
            axl.plot(seg_spectra[s], color=cmap(s / 14), linewidth=1.0, alpha=0.8)
        axl.set_xlim(0, 80)
        axl.set_xlabel('Frequency Bin Index')
        axl.set_ylabel('Normalized Magnitude')
        axl.set_title(f'{ds}: 15-Segment Spectral Overlay', fontsize=12)
        axr1 = fig.add_subplot(gs[0, 1])
        axr1.plot(range(1, 16), seg_ratios, marker='o', color='steelblue')
        axr1.set_xlabel('Segment Index')
        axr1.set_ylabel('Low-Freq Energy Ratio')
        axr1.set_title('Low-Frequency Energy Ratio', fontsize=11)
        axr1.grid(alpha=0.3)
        axr2 = fig.add_subplot(fig.add_gridspec(2, 2)[1, 1])
        axr2.plot(range(1, 16), seg_peaks, marker='s', color='darkorange')
        axr2.set_xlabel('Segment Index')
        axr2.set_ylabel('Peak Frequency Bin')
        axr2.set_title('Peak Frequency Bin Position', fontsize=11)
        axr2.grid(alpha=0.3)
        fig.tight_layout()
        fig.savefig(os.path.join(OUT, f'exp3_drift_{ds}.png'), dpi=200)
        plt.close()
    print(f'exp3 {ds}:', json.dumps(exp3[ds], ensure_ascii=False))
with open(os.path.join(OUT, 'exp3_data.json'), 'w') as f:
    json.dump(exp3, f, indent=2)

print('ALL DONE')
