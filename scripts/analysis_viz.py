"""
Three analyses using trained MixFLinear checkpoints:
1. Frequency Gate Visualization
2. Scaling Analysis (MSE improvement vs channel count)
3. Time-Frequency Contribution Decomposition (g_freq per channel)
"""
import torch, os, sys, json, re
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import rcParams

rcParams['font.size'] = 10
rcParams['axes.unicode_minus'] = False

sys.path.insert(0, '/home/project/FilterNet')

base = '/home/project/FilterNet'
save_dir = os.path.join(base, 'analysis_viz')
os.makedirs(save_dir, exist_ok=True)

# === CONFIG ===
datasets_info = {
    'ETTh2':    {'ch': 7,   'freq': 'Hourly', 'domain': 'ETT'},
    'ETTm1':    {'ch': 7,   'freq': '15-min', 'domain': 'ETT'},
    'ETTm2':    {'ch': 7,   'freq': '15-min', 'domain': 'ETT'},
    'Solar':    {'ch': 137, 'freq': '10-min', 'domain': 'Energy'},
    'PEMS03':   {'ch': 358, 'freq': '5-min',  'domain': 'Traffic'},
    'PEMS-BAY': {'ch': 325, 'freq': '5-min',  'domain': 'Traffic'},
}

# Find checkpoints for pred_len=96
def find_checkpoint(ds_name):
    ckpt_dir = os.path.join(base, 'checkpoints')
    for d in os.listdir(ckpt_dir):
        if d.startswith(ds_name.replace('-','') + '_MixFLinear_336_96'):
            return os.path.join(ckpt_dir, d)
    return None

# === ANALYSIS 1: Frequency Gate Visualization ===
print('=' * 60)
print('Analysis 1: Frequency Gate Visualization')
print('=' * 60)

gate_data = {}

for ds_name, info in datasets_info.items():
    ckpt_path = find_checkpoint(ds_name)
    if not ckpt_path:
        print(f'  {ds_name}: no checkpoint, skipping')
        continue

    # Load checkpoint
    try:
        ckpt = torch.load(os.path.join(ckpt_path, 'checkpoint.pth'),
                         map_location='cpu', weights_only=False)
    except:
        print(f'  {ds_name}: failed to load checkpoint')
        continue

    # Extract gate parameters
    if 'f_gate_r' in ckpt:
        gate_r = torch.sigmoid(ckpt['f_gate_r']).numpy()
        gate_i = torch.sigmoid(ckpt['f_gate_i']).numpy()
        g_freq = torch.sigmoid(ckpt['g_freq']).numpy()
        g_time = torch.softmax(ckpt['g_time'], dim=-1).numpy() if 'g_time' in ckpt else None
    else:
        # Try model state_dict
        s = ckpt if isinstance(ckpt, dict) and 'f_gate_r' in ckpt else None
        if s is None:
            print(f'  {ds_name}: no gate params in checkpoint')
            continue
        gate_r = torch.sigmoid(s['f_gate_r']).numpy()
        gate_i = torch.sigmoid(s['f_gate_i']).numpy()
        g_freq = torch.sigmoid(s.get('g_freq', torch.zeros(1))).numpy()

    gate_data[ds_name] = {
        'gate_r': gate_r,
        'gate_i': gate_i,
        'g_freq': g_freq,
        'ch': info['ch'],
        'domain': info['domain'],
    }
    print(f'  {ds_name}: gates extracted (ch={info["ch"]}, freq_bins={len(gate_r)})')

# Plot frequency gates
if gate_data:
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    axes = axes.flatten()

    for idx, (ds_name, data) in enumerate(sorted(gate_data.items())):
        if idx >= 6: break
        ax = axes[idx]
        freq_bins = len(data['gate_r'])
        freqs = np.arange(freq_bins)

        ax.plot(freqs, data['gate_r'], 'b-', alpha=0.7, label='Real gate', linewidth=1)
        ax.plot(freqs, data['gate_i'], 'r-', alpha=0.7, label='Imag gate', linewidth=1)
        ax.axvline(x=freq_bins//4, color='gray', linestyle='--', alpha=0.3)
        ax.axvline(x=freq_bins//2, color='gray', linestyle='--', alpha=0.3)
        ax.set_title(f'{ds_name} ({data["domain"]}, {data["ch"]}ch)', fontweight='bold')
        ax.set_xlabel('Frequency bin')
        ax.set_ylabel('Gate value (sigmoid)')
        ax.legend(fontsize=8)
        ax.set_ylim(0, 1.05)
        ax.grid(True, alpha=0.3)

    for idx in range(len(gate_data), 6):
        axes[idx].set_visible(False)

    fig.suptitle('MixFLinear Frequency Gate Values by Dataset\nValues near 1 = frequency retained, near 0 = suppressed',
                 fontsize=13, fontweight='bold')
    plt.tight_layout()
    gate_path = os.path.join(save_dir, 'freq_gate_visualization.png')
    plt.savefig(gate_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f'\nSaved: {gate_path}')

# === ANALYSIS 2: g_freq contribution per channel ===
print('\n' + '=' * 60)
print('Analysis 2: Time-Frequency Contribution Decomposition')
print('=' * 60)

contribution_data = {}
for ds_name, data in gate_data.items():
    g_freq = data['g_freq']
    n_ch = data['ch']
    if len(g_freq) != n_ch:
        # g_freq might be scalar or wrong shape
        g_freq = np.full(n_ch, g_freq[0]) if len(g_freq) == 1 else g_freq[:n_ch]
    contribution_data[ds_name] = {
        'g_freq': g_freq,
        'ch': n_ch,
        'domain': data['domain'],
        'avg_freq_weight': float(np.mean(g_freq)),
        'std_freq_weight': float(np.std(g_freq)),
    }
    print(f'  {ds_name}: avg freq weight = {contribution_data[ds_name]["avg_freq_weight"]:.3f} '
          f'(0=time-only, 1=freq-only)')

# Plot contribution histogram
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
axes = axes.flatten()
for idx, (ds_name, data) in enumerate(sorted(contribution_data.items())):
    if idx >= 6: break
    ax = axes[idx]
    ax.hist(data['g_freq'], bins=30, color='steelblue', edgecolor='white', alpha=0.8)
    ax.axvline(x=data['avg_freq_weight'], color='red', linestyle='--', linewidth=2,
               label=f'Mean={data["avg_freq_weight"]:.3f}')
    ax.set_title(f'{ds_name} ({data["domain"]}, {data["ch"]}ch)', fontweight='bold')
    ax.set_xlabel('g_freq (0=Time ← → 1=Freq)')
    ax.set_ylabel('Channels')
    ax.legend(fontsize=8)
    ax.grid(True, alpha=0.3)
for idx in range(len(contribution_data), 6):
    axes[idx].set_visible(False)
fig.suptitle('MixFLinear Time-Freq Contribution per Channel\n0 = pure time-domain, 1 = pure freq-domain',
             fontsize=13, fontweight='bold')
plt.tight_layout()
contrib_path = os.path.join(save_dir, 'time_freq_contribution.png')
plt.savefig(contrib_path, dpi=150, bbox_inches='tight')
plt.close()
print(f'Saved: {contrib_path}')

# === ANALYSIS 3: Scaling Analysis ===
print('\n' + '=' * 60)
print('Analysis 3: MSE Improvement vs Channel Count (Scaling)')
print('=' * 60)

# Data from contrast experiments: (dataset, channels, MixFLinear avg MSE, best_baseline avg MSE)
scaling_data = [
    ('ETTh1', 7, 0.4213, 0.3912),
    ('ETTh2', 7, 0.34205, 0.31971),
    ('ETTm1', 7, 0.33972, 0.33668),
    ('ETTm2', 7, 0.23578, 0.23001),
    ('Exchange', 8, 0.3344, 0.3216),
    ('Weather', 21, 0.2035, 0.2020),
    ('Solar', 137, 0.1873, 0.2036),
    ('Electricity', 321, 0.1489, 0.1526),
    ('PEMS-BAY', 325, 0.5804, 0.6566),
    ('PEMS03', 358, 0.1459, 0.1783),
    ('Traffic', 862, 0.38219, 0.40424),
]

fig, ax = plt.subplots(figsize=(12, 7))
channels = [d[1] for d in scaling_data]
improvements = [(d[3] - d[2]) / d[3] * 100 for d in scaling_data]  # % improvement over best baseline
labels = [d[0] for d in scaling_data]
colors = ['green' if imp > 0 else 'red' for imp in improvements]

bars = ax.bar(range(len(scaling_data)), improvements, color=colors, edgecolor='white', alpha=0.85)
ax.axhline(y=0, color='black', linewidth=0.8)
ax.set_xticks(range(len(scaling_data)))
ax.set_xticklabels([f'{l}\n({c}ch)' for l, c in zip(labels, channels)], fontsize=9)
ax.set_ylabel('MSE Improvement over Best Baseline (%)', fontsize=12)
ax.set_title('MixFLinear: Scaling Analysis\nPositive = MixFLinear wins, Negative = MixFLinear loses',
             fontweight='bold', fontsize=14)
ax.grid(axis='y', alpha=0.3)

# Add value labels
for i, (bar, imp) in enumerate(zip(bars, improvements)):
    ax.text(i, imp + (1 if imp >= 0 else -3), f'{imp:+.1f}%',
            ha='center', fontsize=9, fontweight='bold', color=colors[i])

# Add trend annotation
big_ch = [d for d in scaling_data if d[1] >= 100]
small_ch = [d for d in scaling_data if d[1] < 100]
if big_ch:
    avg_big = np.mean([(d[3]-d[2])/d[3]*100 for d in big_ch])
    ax.annotate(f'Avg improvement\nfor ch>=100: {avg_big:+.1f}%',
                xy=(len(scaling_data)-2, improvements[-2]), fontsize=11,
                bbox=dict(boxstyle='round,pad=0.3', facecolor='lightgreen', alpha=0.8))

plt.tight_layout()
scale_path = os.path.join(save_dir, 'scaling_analysis.png')
plt.savefig(scale_path, dpi=150, bbox_inches='tight')
plt.close()
print(f'Saved: {scale_path}')

# === Save numerical results ===
result_json = os.path.join(save_dir, 'analysis_results.json')
json.dump({
    'gate_data': {k: {'avg_gate_r': float(np.mean(v['gate_r'])),
                       'avg_gate_i': float(np.mean(v['gate_i']))}
                  for k, v in gate_data.items()},
    'contribution': {k: {'avg_freq_weight': v['avg_freq_weight'],
                          'std_freq_weight': v['std_freq_weight']}
                     for k, v in contribution_data.items()},
    'scaling': [{'dataset': d[0], 'ch': d[1], 'mixf_mse': d[2], 'best_baseline_mse': d[3],
                 'improvement_pct': round((d[3]-d[2])/d[3]*100, 2)}
                for d in scaling_data],
}, result_json, indent=2)
print(f'\nSaved: {result_json}')
print('\nAll analyses complete!')
print(f'Results: {save_dir}/')
