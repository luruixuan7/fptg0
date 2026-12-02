# -*- coding: utf-8 -*-
"""Redraw the three corrected figures (data = verified paper Table 1 values)."""
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

mse = json.load(open('fig_mse_data.json'))
models = ['FPTG-Net', 'PaiFilter', 'DLinear', 'RLinear', 'GLinear', 'FITS', 'MixLinear']
preds = [48, 96, 192, 336, 720]
dsets = ['ETTh1','ETTh2','ETTm1','ETTm2','Electricity','Traffic','Weather','Exchange','PEMS03','Solar','PEMS-BAY']
ch = {'ETTh1':7,'ETTh2':7,'ETTm1':7,'ETTm2':7,'Electricity':321,'Traffic':862,
      'Weather':21,'Exchange':8,'PEMS03':358,'Solar':137,'PEMS-BAY':325}
colors = {'FPTG-Net':'#1f77b4','PaiFilter':'#ff7f0e','DLinear':'#2ca02c','RLinear':'#d62728',
          'GLinear':'#9467bd','FITS':'#8c564b','MixLinear':'#e377c2'}

def fptg_avg(ds):  return sum(mse[ds][str(p)][0] for p in preds) / 5
def model_avg(ds, i): return sum(mse[ds][str(p)][i] for p in preds) / 5

# ============ Fig 3: scaling_analysis.png ============
items = []
for ds in dsets:
    best = min(model_avg(ds, i) for i in range(1, 7))
    imp = (best - fptg_avg(ds)) / best * 100
    items.append((ch[ds], ds, imp))
items.sort(key=lambda x: x[0])

fig, ax = plt.subplots(figsize=(12, 7))
for i, (c, ds, imp) in enumerate(items):
    ax.bar(i, imp, color='green' if imp > 0 else 'red', edgecolor='white', alpha=0.85)
    ax.text(i, imp + (1 if imp >= 0 else -3), f'{imp:+.1f}%', ha='center',
            fontsize=9, fontweight='bold', color='green' if imp > 0 else 'red')
ax.axhline(y=0, color='black', linewidth=0.8)
ax.set_xticks(range(len(items)))
ax.set_xticklabels([f'{ds}\n({c}ch)' for c, ds, _ in items], fontsize=9)
ax.set_ylabel('MSE Improvement over Best Baseline Average (%)', fontsize=12)
ax.set_title('FPTG-Net: Scaling Analysis\nPositive = FPTG-Net wins, Negative = FPTG-Net loses',
             fontweight='bold', fontsize=14)
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('analysis_viz/scaling_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print('saved scaling_analysis.png')

# ============ Fig 7: compare_predlen_degradation.png (7 models x 5 datasets) ============
sel = ['Electricity', 'Traffic', 'PEMS03', 'ETTh1', 'Exchange']
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
axes = axes.flatten()
for ai, ds in enumerate(sel):
    ax = axes[ai]
    for mi, m in enumerate(models):
        vals = [mse[ds][str(p)][mi] for p in preds]
        lw = 2.6 if m == 'FPTG-Net' else 1.3
        ax.plot(preds, vals, marker='o', markersize=4, linewidth=lw,
                color=colors[m], label=m, alpha=0.95)
    ax.set_title(ds, fontweight='bold', fontsize=13)
    ax.set_xlabel('Prediction Length')
    ax.set_ylabel('MSE')
    ax.grid(alpha=0.3)
axes[5].axis('off')
handles, labels = axes[0].get_legend_handles_labels()
fig.legend(handles, labels, loc='lower center', ncol=7, fontsize=11, frameon=False)
plt.tight_layout(rect=[0, 0.04, 1, 1])
plt.savefig('analysis_viz/compare_predlen_degradation.png', dpi=150, bbox_inches='tight')
plt.close()
print('saved compare_predlen_degradation.png')

# ============ Fig 8: compare_channel_scaling.png (4 models) ============
m4 = ['FPTG-Net', 'PaiFilter', 'DLinear', 'MixLinear']
rows = []
for ds in dsets:
    best = min(model_avg(ds, i) for i in range(1, 7))
    imps = [(best - model_avg(ds, models.index(m))) / best * 100 for m in m4]
    rows.append((ch[ds], ds, imps))
rows.sort(key=lambda x: x[0])

fig, ax = plt.subplots(figsize=(13, 7))
for mi, m in enumerate(m4):
    xs = range(len(rows))
    ys = [r[2][mi] for r in rows]
    lw = 2.6 if m == 'FPTG-Net' else 1.6
    ax.plot(xs, ys, marker='o', markersize=5, linewidth=lw, color=colors[m], label=m)
ax.axhline(y=0, color='black', linewidth=0.8)
ax.set_xticks(range(len(rows)))
ax.set_xticklabels([f'{ds}\n({c}ch)' for c, ds, _ in rows], fontsize=9)
ax.set_ylabel('MSE Improvement over Best Baseline Average (%)', fontsize=12)
ax.set_title('Channel Scaling Analysis: FPTG-Net vs Frequency/Linear Baselines',
             fontweight='bold', fontsize=14)
ax.grid(axis='y', alpha=0.3)
ax.legend(fontsize=11)
plt.tight_layout()
plt.savefig('analysis_viz/compare_channel_scaling.png', dpi=150, bbox_inches='tight')
plt.close()
print('saved compare_channel_scaling.png')
