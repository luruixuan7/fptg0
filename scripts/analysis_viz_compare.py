"""
Comparative Visualization: MixFLinear vs PaiFilter vs MixLinear vs DLinear
Generated from existing contrast experiment results.
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np, json, os

save_dir = r'E:\project1\time6\FilterNet\analysis_viz'
os.makedirs(save_dir, exist_ok=True)

# ============================================================
# Data from contrast experiments (11 datasets, L=336, P=96)
# ============================================================
datasets = ['ETTh1','ETTh2','ETTm1','ETTm2','Electricity','Traffic','Weather','Exchange','PEMS03','Solar','PEMS-BAY']
channels = [7,7,7,7,321,862,21,8,358,137,325]

# P=96 MSE values for 4 key models (extracted from result files)
mse_p96 = {
    'MixFLinear': [0.374476, 0.296956, 0.301992, 0.170821, 0.126556, 0.361282, 0.146799, 0.087981, 0.119989, 0.184998, 0.531854],
    'PaiFilter':  [0.386461, 0.301032, 0.293392, 0.177360, 0.136835, 0.399359, 0.147544, 0.097293, 0.161651, 0.206884, 0.595284],
    'DLinear':    [0.370679, 0.295925, 0.301802, 0.166716, 0.139953, 0.410042, 0.174647, 0.081329, 0.186841, 0.221676, 0.627699],
    'MixLinear':  [0.366650, 0.289948, 0.328615, 0.178590, 0.146702, 0.415226, 0.187622, 0.101650, 0.208239, 0.253274, 0.687521],
}

# Full pred_len data for all 4 models (5 pred_lens each)
pred_lens = [48, 96, 192, 336, 720]
mse_all = {}
for model in ['MixFLinear','PaiFilter','DLinear','MixLinear']:
    mse_all[model] = {}
    for ds in datasets:
        mse_all[model][ds] = []

# Fill from known data (result_contrast_complete.txt and result_final.txt)
raw = {}
raw['ETTh1'] = {
    'MixFLinear': [0.346883,0.374476,0.413271,0.448540,0.523570],
    'PaiFilter':  [0.358087,0.386461,0.426105,0.433551,0.458322],
    'DLinear':    [0.343254,0.370679,0.403882,0.437015,0.500679],
    'MixLinear':  [0.343986,0.366650,0.401404,0.424364,0.419729],
}
raw['ETTh2'] = {
    'MixFLinear': [0.228089,0.296956,0.362506,0.386999,0.435684],
    'PaiFilter':  [0.244281,0.301032,0.368207,0.379558,0.445240],
    'DLinear':    [0.223413,0.295925,0.370846,0.469180,0.639130],
    'MixLinear':  [0.242931,0.289948,0.348709,0.367786,0.390357],
}
raw['ETTm1'] = {
    'MixFLinear': [0.257290,0.301992,0.332809,0.376429,0.430088],
    'PaiFilter':  [0.256690,0.293392,0.329739,0.368523,0.435035],
    'DLinear':    [0.271885,0.301802,0.335588,0.376761,0.426504],
    'MixLinear':  [0.332201,0.328615,0.349936,0.381104,0.430852],
}
raw['ETTm2'] = {
    'MixFLinear': [0.129344,0.170821,0.234554,0.278671,0.365521],
    'PaiFilter':  [0.133360,0.177360,0.237874,0.295849,0.374056],
    'DLinear':    [0.128597,0.166716,0.234793,0.277447,0.419815],
    'MixLinear':  [0.148349,0.178590,0.230619,0.281159,0.373190],
}
raw['Electricity'] = {
    'MixFLinear': [0.107627,0.126556,0.146618,0.163741,0.199806],
    'PaiFilter':  [0.118791,0.136835,0.154390,0.170990,0.209946],
    'DLinear':    [0.124845,0.139953,0.153607,0.169143,0.203640],
    'MixLinear':  [0.135057,0.146702,0.162151,0.178956,0.219884],
}
raw['Traffic'] = {
    'MixFLinear': [0.333959,0.361282,0.384463,0.398875,0.432361],
    'PaiFilter':  [0.375777,0.399359,0.416896,0.429874,0.459322],
    'DLinear':    [0.393175,0.410042,0.422605,0.435957,0.465678],
    'MixLinear':  [0.401377,0.415226,0.432754,0.447535,0.478465],
}
raw['Weather'] = {
    'MixFLinear': [0.116344,0.146799,0.189004,0.243051,0.322439],
    'PaiFilter':  [0.115505,0.147544,0.188694,0.241499,0.316987],
    'DLinear':    [0.137731,0.174647,0.220516,0.265659,0.337470],
    'MixLinear':  [0.156647,0.187622,0.227475,0.273517,0.338904],
}
raw['Exchange'] = {
    'MixFLinear': [0.049373,0.087981,0.183413,0.375868,0.975533],
    'PaiFilter':  [0.054392,0.097293,0.201111,0.363675,0.956298],
    'DLinear':    [0.050719,0.081329,0.159079,0.293864,1.035558],
    'MixLinear':  [0.059546,0.101650,0.195546,0.341608,0.989803],
}
raw['PEMS03'] = {
    'MixFLinear': [0.092951,0.119989,0.150294,0.164157,0.201834],
    'PaiFilter':  [0.126245,0.161651,0.185732,0.201532,0.252658],
    'DLinear':    [0.151156,0.186841,0.203808,0.220544,0.290228],
    'MixLinear':  [0.186185,0.208239,0.224183,0.248407,0.314656],
}
raw['Solar'] = {
    'MixFLinear': [0.150361,0.184998,0.195938,0.199557,0.205571],
    'PaiFilter':  [0.172466,0.206884,0.228929,0.239145,0.235577],
    'DLinear':    [0.190911,0.221676,0.249634,0.269091,0.270817],
    'MixLinear':  [0.242514,0.253274,0.282508,0.307996,0.297687],
}
raw['PEMS-BAY'] = {
    'MixFLinear': [0.457555,0.531854,0.587274,0.615969,0.709355],
    'PaiFilter':  [0.510856,0.595284,0.649364,0.695006,0.864411],
    'DLinear':    [0.556787,0.627699,0.666504,0.710149,0.872336],
    'MixLinear':  [0.649822,0.687521,0.715388,0.762315,0.955769],
}

colors = {'MixFLinear':'#2196F3','PaiFilter':'#FF9800','DLinear':'#4CAF50','MixLinear':'#9C27B0'}
linestyle = {'MixFLinear':'o-','PaiFilter':'s--','DLinear':'^:','MixLinear':'d-.'}

# ============================================================
# Chart 1: MSE Bar Chart (P=96, all 11 datasets, 4 models)
# ============================================================
print("Chart 1: MSE Comparison (P=96, 11 datasets)")
fig, ax = plt.subplots(figsize=(20, 7))
x = np.arange(len(datasets))
w = 0.2
for i, model in enumerate(['MixFLinear','PaiFilter','DLinear','MixLinear']):
    vals = mse_p96[model]
    bars = ax.bar(x + i*w - 1.5*w, vals, w, label=model, color=colors[model], alpha=0.85)
ax.set_xticks(x)
ax.set_xticklabels([f'{d}\n({c}ch)' for d,c in zip(datasets,channels)], fontsize=8)
ax.set_ylabel('MSE', fontsize=12)
ax.set_title('Model Comparison: MSE at P=96 (L=336)', fontweight='bold', fontsize=14)
ax.legend(fontsize=11)
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(save_dir,'compare_mse_bar.png'), dpi=150, bbox_inches='tight')
plt.close()

# ============================================================
# Chart 2: Pred_len Degradation (Electricity vs ETTh1, 4 models)
# ============================================================
print("Chart 2: Prediction Length Degradation")
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
for idx, ds in enumerate(['Electricity','ETTh1']):
    ax = axes[idx]
    for model in ['MixFLinear','PaiFilter','DLinear','MixLinear']:
        ax.plot(pred_lens, raw[ds][model], linestyle[model], color=colors[model],
                label=model, linewidth=2, markersize=7)
    ax.set_title(f'{ds} ({321 if ds=="Electricity" else 7}ch)', fontweight='bold', fontsize=13)
    ax.set_xlabel('Prediction Length'); ax.set_ylabel('MSE')
    ax.legend(fontsize=10); ax.grid(True, alpha=0.3)
    # Annotate gap
    gap = raw[ds]['PaiFilter'][-1] - raw[ds]['MixFLinear'][-1]
    ax.annotate(f'MF advantage at P=720: {gap:.3f}', xy=(720, raw[ds]['MixFLinear'][-1]),
                fontsize=9, color='blue')
fig.suptitle('MSE Degradation vs Prediction Length', fontweight='bold', fontsize=14)
plt.tight_layout()
plt.savefig(os.path.join(save_dir,'compare_predlen_degradation.png'), dpi=150, bbox_inches='tight')
plt.close()

# ============================================================
# Chart 3: Channel Scaling Comparison (all 4 models)
# ============================================================
print("Chart 3: Channel Scaling Comparison")
fig, ax = plt.subplots(figsize=(14, 7))
# Compute improvement over dataset-average for each model
baseline_avg = {}
for ds in datasets:
    vals = [mse_p96[m][datasets.index(ds)] for m in ['MixFLinear','PaiFilter','DLinear','MixLinear']]
    baseline_avg[ds] = np.mean(vals)

sorted_idx = np.argsort(channels)
sorted_ch = [channels[i] for i in sorted_idx]
sorted_ds = [datasets[i] for i in sorted_idx]

for model in ['MixFLinear','PaiFilter','DLinear','MixLinear']:
    vals = [mse_p96[model][i] for i in sorted_idx]
    improv = [(baseline_avg[datasets[i]] - v)/baseline_avg[datasets[i]]*100 for i,v in zip(sorted_idx,vals)]
    ax.plot(sorted_ch, improv, linestyle[model], color=colors[model], label=model, linewidth=2, markersize=8)

# Label datasets
for i, (ch, ds, imp) in enumerate(zip(sorted_ch, sorted_ds,
    [(baseline_avg[d] - mse_p96['MixFLinear'][datasets.index(d)])/baseline_avg[d]*100 for d in sorted_ds])):
    ax.annotate(ds, (ch, imp), fontsize=8, textcoords="offset points", xytext=(0,10))

ax.set_xlabel('Number of Channels', fontsize=12)
ax.set_ylabel('MSE Improvement over Average (%)', fontsize=12)
ax.set_title('Channel Scaling: All Models (P=96)', fontweight='bold', fontsize=14)
ax.axhline(y=0, color='black', linewidth=0.8)
ax.legend(fontsize=11); ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(save_dir,'compare_channel_scaling.png'), dpi=150, bbox_inches='tight')
plt.close()

# ============================================================
# Chart 4: Win/Loss Heatmap (7 models x 11 datasets, P=96)
# ============================================================
print("Chart 4: Win/Loss Heatmap")
all_mse_p96 = {
    'MixFLinear': mse_p96['MixFLinear'],
    'PaiFilter': mse_p96['PaiFilter'],
    'DLinear': mse_p96['DLinear'],
    'RLinear': [0.371671,0.275149,0.304750,0.164190,0.143254,0.411774,0.175118,0.091552,0.191097,0.231416,0.637401],
    'GLinear': [0.386301,0.308104,0.294620,0.174484,0.131252,0.386271,0.146208,0.092437,0.154235,0.196634,0.586085],
    'FITS': [0.398067,0.280776,0.303776,0.166644,0.188284,0.529559,0.176040,0.094556,0.192153,0.232154,0.643780],
    'MixLinear': mse_p96['MixLinear'],
}
models = ['MixFLinear','PaiFilter','DLinear','RLinear','GLinear','FITS','MixLinear']
n_m = len(models)
heatmap = np.zeros((n_m, len(datasets)))
for i, m in enumerate(models):
    for j, ds in enumerate(datasets):
        vals = [all_mse_p96[mm][j] for mm in models]
        best = min(vals)
        heatmap[i,j] = (best - all_mse_p96[m][j]) / best * 100  # % worse than best

fig, ax = plt.subplots(figsize=(18, 6))
im = ax.imshow(heatmap, cmap='RdYlGn_r', aspect='auto', vmin=20, vmax=0)
ax.set_xticks(range(len(datasets)))
ax.set_xticklabels([f'{d}\n({c}ch)' for d,c in zip(datasets,channels)], fontsize=8)
ax.set_yticks(range(n_m))
ax.set_yticklabels(models, fontsize=10)
for i in range(n_m):
    for j in range(len(datasets)):
        val = heatmap[i,j]
        color = 'white' if val > 10 else 'black'
        ax.text(j, i, f'{val:.1f}%', ha='center', va='center', fontsize=7, color=color, fontweight='bold')
ax.set_title('MSE Gap from Best Model (P=96)\nGreen=close to best, Red=far from best', fontweight='bold', fontsize=13)
plt.colorbar(im, ax=ax, label='% worse than best')
plt.tight_layout()
plt.savefig(os.path.join(save_dir,'compare_heatmap.png'), dpi=150, bbox_inches='tight')
plt.close()

print(f"\nAll 4 charts saved to {save_dir}/")
print("Files: compare_mse_bar.png, compare_predlen_degradation.png, compare_channel_scaling.png, compare_heatmap.png")
