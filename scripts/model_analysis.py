#!/usr/bin/env python3
"""
MixFLinear Model Analysis (5 experiments)
Datasets: ETTh1, Electricity, Traffic, Exchange, PEMS03
Pred lens: 96, 336  (Exp5: 96)
Compare: MixFLinear vs PaiFilter vs MixLinear vs DLinear
"""
import torch, os, sys, json, time, math, warnings, importlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
warnings.filterwarnings('ignore')

BASE = '/home/project/FilterNet'
SAVE = os.path.join(BASE, 'analysis_viz')
CKPT = os.path.join(BASE, 'checkpoints')
os.makedirs(SAVE, exist_ok=True)
sys.path.insert(0, BASE)

DATASETS = ['ETTh1','Electricity','Traffic','Exchange','PEMS03']
DS_ALIAS = {'Electricity':'ECL','Traffic':'Traffic','Exchange':'Exchange','ETTh1':'ETTh1','PEMS03':'PEMS03'}
CHANNELS = {'ETTh1':7,'Electricity':321,'Traffic':862,'Exchange':8,'PEMS03':358}
PRED_LENS = [96,336]
COLORS = {'MixFLinear':'#2196F3','PaiFilter':'#FF9800','DLinear':'#4CAF50','MixLinear':'#9C27B0',
          'RLinear':'#E91E63','GLinear':'#00BCD4','FITS':'#795548'}

# ============================================================
# Helper: find checkpoint
# ============================================================
def find_ckpt(ds_alias, model_prefix, pl):
    """Find checkpoint directory. model_prefix = 'MixFLinear' or 'PaiFilter' etc."""
    for d in os.listdir(CKPT):
        if d.startswith(f'{ds_alias}_{model_prefix}_336_{pl}'):
            return os.path.join(CKPT, d)
    return None

def load_test_result(ds_alias, model_prefix, pl):
    """Load test MSE/MAE from checkpoint. model_prefix = 'MixFLinear' or 'PaiFilter' etc."""
    for d in os.listdir(CKPT):
        # More flexible matching: ds_alias at start, model_prefix anywhere, then _336_{pl}
        if d.startswith(ds_alias) and model_prefix in d and f'_336_{pl}_' in d:
            # Skip ablation variants for MixFLinear
            if model_prefix == 'MixFLinear' and any(x in d for x in ['freqOnly','noPhase','noFiLM','singlePred','shallowFreq','freqRetain','depth']):
                continue
            ckpt_path = os.path.join(CKPT, d, 'checkpoint.pth')
            if os.path.exists(ckpt_path):
                return torch.load(ckpt_path, map_location='cpu', weights_only=False)
    return None

# ============================================================
# Utility: train model on synthetic data
# ============================================================
def train_synthetic(model_cls, model_name, configs_base, x, y, epochs=200):
    configs = type('C',(),{k:v for k,v in configs_base.__dict__.items() if not k.startswith('_')})()
    configs.seq_len = x.shape[1]; configs.pred_len = y.shape[1]
    configs.enc_in = x.shape[2]
    # Set required attrs
    for attr in ['task_name','hidden_size','moving_avg','top_k','num_kernels','d_layers',
                 'n_heads','factor','embed','freq','activation','output_attention','individual',
                 'd_model','d_ff','dropout','e_layers']:
        if not hasattr(configs, attr):
            setattr(configs, attr, 1 if attr in ['e_layers','d_layers','n_heads','factor'] else
                     '' if attr in ['embed','freq','activation','task_name'] else
                     False if attr in ['output_attention','individual'] else
                     128 if attr in ['d_model','d_ff','hidden_size'] else
                     13 if attr=='moving_avg' else 5 if attr=='top_k' else 6 if attr=='num_kernels' else 0)
    try:
        model = model_cls(configs)
        opt = torch.optim.Adam(model.parameters(), lr=0.01)
        for ep in range(epochs):
            pred = model(x, None, None, None)
            loss = ((pred - y)**2).mean()
            opt.zero_grad(); loss.backward(); opt.step()
        with torch.no_grad():
            pred = model(x, None, None, None)
            mse = ((pred - y)**2).mean().item()
        return mse, pred.squeeze().numpy()
    except Exception as e:
        print(f'  {model_name} ERROR: {e}')
        return None, None

# ============================================================
# EXPERIMENT 1: Filter Modeling Capability
# ============================================================
print('='*70)
print('EXP1: Filter Modeling Capability')
print('='*70)

def gen_trend(n=336, noise=0.1):
    t = np.arange(n); return (0.5*t/n + np.sin(2*np.pi*t/50) + np.random.randn(n)*noise).astype(np.float32)

def gen_seasonal(n=336, noise=0.1):
    t = np.arange(n); return (np.sin(2*np.pi*t/24)+0.5*np.cos(2*np.pi*t/168)+np.random.randn(n)*noise).astype(np.float32)

def gen_mixed(n=336, noise=0.1):
    return ((gen_trend(n,noise)+gen_seasonal(n,noise))/2).astype(np.float32)

np.random.seed(42)
signals = {}
for st in ['Trend','Seasonal','Mixed']:
    signals[st] = {}
    for nl in [0.0, 0.1, 0.3]:
        gen_fn = {'Trend':gen_trend,'Seasonal':gen_seasonal,'Mixed':gen_mixed}[st]
        signals[st][nl] = gen_fn(336, nl)

# Load model classes
from models.MixFLinear import Model as MF
from models.PaiFilter import Model as PF
from models.DLinear import Model as DL

configs_base = type('C',(),{'d_model':32,'d_ff':32,'dropout':0,'e_layers':1,'embed':'fixed',
    'freq':'h','activation':'gelu','output_attention':False,'individual':False,
    'task_name':'long_term_forecast','hidden_size':256,'moving_avg':13,
    'top_k':5,'num_kernels':6,'d_layers':1,'n_heads':1,'factor':1})()

exp1 = {}
for st, ndict in signals.items():
    exp1[st] = {}
    for nl, sig in ndict.items():
        x = torch.FloatTensor(sig[:-96]).unsqueeze(0).unsqueeze(-1)
        y = torch.FloatTensor(sig[-96:]).unsqueeze(0).unsqueeze(-1)
        exp1[st][f'noise_{nl}'] = {}
        for mn, mc in [('MixFLinear',MF),('PaiFilter',PF)]:
            mse, _ = train_synthetic(mc, mn, configs_base, x, y, 200)
            if mse is not None:
                exp1[st][f'noise_{nl}'][mn] = round(mse,6)
                print(f'  {st} n={nl} {mn}: MSE={mse:.6f}')

with open(os.path.join(SAVE,'exp1_synthetic.json'),'w') as f:
    json.dump(exp1, f, indent=2)

# Plot Exp1
fig, axes = plt.subplots(3,3,figsize=(18,14))
for i, st in enumerate(['Trend','Seasonal','Mixed']):
    for j, nl in enumerate([0.0,0.1,0.3]):
        ax = axes[i,j]; ax.plot(signals[st][nl],'gray',alpha=0.5,linewidth=1)
        ax.set_title(f'{st} (noise={nl})')

fig2, ax2 = plt.subplots(figsize=(12,6))
x_pos = np.arange(9); w = 0.25
for mi, mn in enumerate(['MixFLinear','PaiFilter','DLinear']):
    vals = [exp1[st][f'noise_{nl}'].get(mn,0) for st in ['Trend','Seasonal','Mixed'] for nl in [0.0,0.1,0.3]]
    ax2.bar(x_pos+mi*w, vals, w, label=mn, color=COLORS.get(mn,'gray'))
ax2.set_xticks(x_pos+w)
ax2.set_xticklabels([f'{st}\nn={nl}' for st in ['Trend','Seasonal','Mixed'] for nl in [0.0,0.1,0.3]],fontsize=7)
ax2.set_ylabel('MSE'); ax2.set_title('Exp1: Filter Modeling Capability',fontweight='bold'); ax2.legend()
plt.tight_layout(); fig.savefig(os.path.join(SAVE,'exp1_signals.png'),dpi=150)
fig2.savefig(os.path.join(SAVE,'exp1_modeling.png'),dpi=150); plt.close('all')
print('Exp1 done.')

# ============================================================
# EXPERIMENT 2: Shared vs Unique (DLinear per-channel as unique proxy)
# ============================================================
print('\n'+'='*70)
print('EXP2: Shared vs Unique Channel Filters')
print('='*70)

# Use contrast result data from result_final.txt / result_contrast_complete.txt
# MixFLinear = shared freq filters; DLinear = per-channel independent weights
contrast_mse = {
    'ETTh1': {
        'MixFLinear': {48:0.346883,96:0.374476,192:0.413271,336:0.448540,720:0.523570},
        'DLinear':    {48:0.343254,96:0.370679,192:0.403882,336:0.437015,720:0.500679},
        'PaiFilter':  {48:0.358087,96:0.386461,192:0.426105,336:0.433551,720:0.458322},
        'MixLinear':  {48:0.343986,96:0.366650,192:0.401404,336:0.424364,720:0.419729},
    },
    'Electricity': {
        'MixFLinear': {48:0.107627,96:0.126556,192:0.146618,336:0.163741,720:0.199806},
        'DLinear':    {48:0.124845,96:0.139953,192:0.153607,336:0.169143,720:0.203640},
        'PaiFilter':  {48:0.118791,96:0.136835,192:0.154390,336:0.170990,720:0.209946},
        'MixLinear':  {48:0.135057,96:0.146702,192:0.162151,336:0.178956,720:0.219884},
    },
    'Traffic': {
        'MixFLinear': {48:0.333959,96:0.361282,192:0.384463,336:0.398875,720:0.432361},
        'DLinear':    {48:0.393175,96:0.410042,192:0.422605,336:0.435957,720:0.465678},
        'PaiFilter':  {48:0.375777,96:0.399359,192:0.416896,336:0.429874,720:0.459322},
        'MixLinear':  {48:0.401377,96:0.415226,192:0.432754,336:0.447535,720:0.478465},
    },
    'Exchange': {
        'MixFLinear': {48:0.049373,96:0.087981,192:0.183413,336:0.375868,720:0.975533},
        'DLinear':    {48:0.050719,96:0.081329,192:0.159079,336:0.293864,720:1.035558},
        'PaiFilter':  {48:0.054392,96:0.097293,192:0.201111,336:0.363675,720:0.956298},
        'MixLinear':  {48:0.059546,96:0.101650,192:0.195546,336:0.341608,720:0.989803},
    },
    'PEMS03': {
        'MixFLinear': {48:0.092951,96:0.119989,192:0.150294,336:0.164157,720:0.201834},
        'DLinear':    {48:0.151156,96:0.186841,192:0.203808,336:0.220544,720:0.290228},
        'PaiFilter':  {48:0.126245,96:0.161651,192:0.185732,336:0.201532,720:0.252658},
        'MixLinear':  {48:0.186185,96:0.208239,192:0.224183,336:0.248407,720:0.314656},
    },
}

exp2 = {}
fig, axes = plt.subplots(2,3,figsize=(18,10))
axes = axes.flatten()
for i, ds in enumerate(DATASETS):
    ax = axes[i]
    mf = [contrast_mse[ds]['MixFLinear'][pl] for pl in PRED_LENS]
    dl = [contrast_mse[ds]['DLinear'][pl] for pl in PRED_LENS]
    x = np.arange(len(PRED_LENS))
    ax.bar(x-0.15, mf, 0.3, label='MF(shared freq)',color=COLORS['MixFLinear'])
    ax.bar(x+0.15, dl, 0.3, label='DL(per-ch unique)',color=COLORS['DLinear'])
    ax.set_xticks(x); ax.set_xticklabels([f'P={p}' for p in PRED_LENS])
    ax.set_title(f'{ds} ({CHANNELS[ds]}ch)',fontweight='bold')
    ax.set_ylabel('MSE'); ax.legend(fontsize=8)
    exp2[ds] = {'MF_shared':{str(pl):mf[j] for j,pl in enumerate(PRED_LENS)},
                'DL_unique':{str(pl):dl[j] for j,pl in enumerate(PRED_LENS)}}
axes[5].set_visible(False)
fig.suptitle('Exp2: Shared vs Unique Channel Filters (lower=better)',fontweight='bold',fontsize=14)
plt.tight_layout(); plt.savefig(os.path.join(SAVE,'exp2_shared_vs_unique.png'),dpi=150); plt.close()
with open(os.path.join(SAVE,'exp2_shared_vs_unique.json'),'w') as f: json.dump(exp2,f,indent=2)
print('Exp2 done.')

# ============================================================
# EXPERIMENT 3: Prediction Visualization (bar chart comparison)
# ============================================================
print('\n'+'='*70)
print('EXP3: Prediction Visualization')
print('='*70)

fig, axes = plt.subplots(2,3,figsize=(20,12))
axes = axes.flatten()
for i, ds in enumerate(DATASETS):
    ax = axes[i]
    x = np.arange(len(PRED_LENS)*4)
    bar_idx = 0
    for pl in PRED_LENS:
        for mn in ['MixFLinear','PaiFilter','MixLinear','DLinear']:
            val = contrast_mse[ds][mn][pl]
            ax.bar(bar_idx, val, color=COLORS.get(mn,'gray'),label=mn if bar_idx<4 else '')
            bar_idx += 1
    ax.set_xticks([1.5, 5.5])
    ax.set_xticklabels([f'P=96','P=336'])
    ax.set_title(f'{ds} ({CHANNELS[ds]}ch)',fontweight='bold')
    ax.set_ylabel('MSE')
    if i==0: ax.legend(fontsize=7,ncol=4)
axes[5].set_visible(False)
fig.suptitle('Exp3: Model Comparison - MSE by Dataset & Pred Len',fontweight='bold',fontsize=14)
plt.tight_layout(); plt.savefig(os.path.join(SAVE,'exp3_comparison.png'),dpi=150); plt.close()
print('Exp3 done.')

# ============================================================
# EXPERIMENT 4: Spectrum vs Prediction Length
# ============================================================
print('\n'+'='*70)
print('EXP4: Spectrum vs Prediction Length')
print('='*70)

# Exp4: Only PEMS03 has complete MixFLinear+PaiFilter checkpoints across all 5 pred_lens
# with frequency gate parameters (f_gate_r). Other datasets either lack PaiFilter
# checkpoints or have gates at initialization (~0.5), not meaningful for analysis.
exp4 = {}
for ds in ['PEMS03']:
    exp4[ds] = {}
    ds_alias = DS_ALIAS[ds]
    for pl in [48,96,192,336,720]:
        for mn in ['MixFLinear','PaiFilter']:
            ckpt = load_test_result(ds_alias, mn, pl)
            if ckpt and 'f_gate_r' in ckpt:
                gate_r = torch.sigmoid(ckpt['f_gate_r']).numpy()
                n = len(gate_r)
                lo = float(np.mean(gate_r[:n//4]))
                mi = float(np.mean(gate_r[n//4:n//2]))
                hi = float(np.mean(gate_r[n//2:]))
                exp4[ds][f'{mn}_P{pl}'] = {'low':lo,'mid':mi,'high':hi}
                print(f'  {ds} {mn} P={pl}: lo={lo:.3f} mi={mi:.3f} hi={hi:.3f}')

# Plot: Only PEMS03 (only dataset with complete MF+PF checkpoints with gate params)
fig, ax = plt.subplots(figsize=(12,6))
ds = 'PEMS03'
for mn, lc in [('MixFLinear','#2196F3'),('PaiFilter','#FF9800')]:
    for band, bc, ls in [('low','blue','-'),('mid','green','--'),('high','red',':')]:
        vals = []; x_vals = []
        for pl in [48,96,192,336,720]:
            k = f'{mn}_P{pl}'
            if k in exp4[ds]:
                vals.append(exp4[ds][k][band]); x_vals.append(pl)
        if vals: ax.plot(x_vals, vals, ls, color=bc, label=f'{mn}_{band}',linewidth=1.5)
ax.set_title(f'Exp4: Frequency Energy Distribution - {ds} ({CHANNELS[ds]}ch)\n'
             '(Only PEMS03 has complete MF+PF checkpoints with trained gate params)',fontweight='bold')
ax.set_xlabel('Prediction Length'); ax.set_ylabel('Gate Value (Energy Ratio)')
ax.legend(fontsize=9); ax.grid(True,alpha=0.3)
plt.tight_layout(); plt.savefig(os.path.join(SAVE,'exp4_spectrum.png'),dpi=150); plt.close()
with open(os.path.join(SAVE,'exp4_spectrum.json'),'w') as f: json.dump(exp4,f,indent=2)
print('Exp4 done.')

# ============================================================
# EXPERIMENT 5: Efficiency Analysis (P=96, all 6 models)
# ============================================================
print('\n'+'='*70)
print('EXP5: Efficiency Analysis')
print('='*70)

EFF_MODELS = {
    'MixFLinear': ('MixFLinear', {'top_k':5,'num_kernels':6,'moving_avg':13,'factor':1,'d_layers':1,'n_heads':1}),
    'PaiFilter': ('PaiFilter', {}),
    'DLinear': ('DLinear', {}),
    'MixLinear': ('MixLinear', {}),
    'RLinear': ('RLinear', {}),
    'GLinear': ('GLinear', {}),
}

exp5 = {}
for ds in DATASETS[:3]:  # ETTh1, Electricity, Traffic as representatives
    ch = CHANNELS[ds]
    exp5[ds] = {}
    for mn, (mod_name, extra) in EFF_MODELS.items():
        try:
            configs = type('C',(),{'seq_len':336,'pred_len':96,'enc_in':ch,'d_model':128,
                'd_ff':128,'dropout':0,'e_layers':1,'embed':'timeF','freq':'h',
                'activation':'gelu','output_attention':False,'individual':False,
                'task_name':'long_term_forecast','hidden_size':256,'moving_avg':13})()
            for k,v in extra.items(): setattr(configs,k,v)
            mod = importlib.import_module(f'models.{mod_name}')
            model = mod.Model(configs)
            n_params = sum(p.numel() for p in model.parameters())

            x = torch.randn(4,336,ch)
            if torch.cuda.is_available():
                model.cuda(); x=x.cuda()
                torch.cuda.reset_peak_memory_stats()
                _ = model(x,None,None,None)
                mem = torch.cuda.max_memory_allocated()/1024**2
                model.cpu(); x=x.cpu()
            else:
                mem = 0

            opt = torch.optim.Adam(model.parameters(),lr=0.001)
            t0=time.time()
            for _ in range(5):
                pred=model(x,None,None,None)
                loss=((pred-x[:,-96:,:])**2).mean()
                opt.zero_grad();loss.backward();opt.step()
            train_t = time.time()-t0

            t0=time.time()
            with torch.no_grad():
                for _ in range(30): _=model(x,None,None,None)
            infer_t = (time.time()-t0)/30

            exp5[ds][mn] = {'params_M':round(n_params/1e6,2),'memory_MB':round(mem,1),
                'train_5iter_s':round(train_t,2),'infer_ms':round(infer_t*1000,2)}
            print(f'  {ds} {mn}: {n_params/1e6:.2f}M, {mem:.1f}MB, train={train_t:.2f}s, infer={infer_t*1000:.2f}ms')
        except Exception as e:
            print(f'  {ds} {mn}: ERROR {e}')

# Plot Exp5
fig, axes = plt.subplots(2,2,figsize=(18,12))
metrics = ['params_M','memory_MB','train_5iter_s','infer_ms']
titles = ['Parameters (M)','GPU Memory (MB)','Training Time (5 iter, s)','Inference Time (ms)']
for mi, (metric, title) in enumerate(zip(metrics,titles)):
    ax = axes[mi//2][mi%2]
    xp = np.arange(3); w = 0.12
    for ji, mn in enumerate(EFF_MODELS):
        vals = [exp5[ds].get(mn,{}).get(metric,0) for ds in DATASETS[:3]]
        ax.bar(xp+ji*w-2.5*w, vals, w, label=mn, color=COLORS.get(mn,'gray'))
    ax.set_xticks(xp); ax.set_xticklabels(DATASETS[:3]); ax.set_title(title); ax.legend(fontsize=7)
fig.suptitle('Exp5: Efficiency Analysis',fontweight='bold',fontsize=14)
plt.tight_layout(); plt.savefig(os.path.join(SAVE,'exp5_efficiency.png'),dpi=150); plt.close()
with open(os.path.join(SAVE,'exp5_efficiency.json'),'w') as f: json.dump(exp5,f,indent=2)
print('Exp5 done.')

print(f'\nAll 5 experiments complete! Results: {SAVE}/')
print('exp1_synthetic.json/png, exp2_shared_vs_unique.json/png, exp3_comparison.png')
print('exp4_spectrum.json/png, exp5_efficiency.json/png')
