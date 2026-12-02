# -*- coding: utf-8 -*-
"""Extract learned frequency gate parameters from MixFLinear checkpoints for Figure 6."""
import torch, os, json
import numpy as np

CKPT = '/home/project/FilterNet/checkpoints'
datasets = ['ETTh2', 'ETTm1', 'ETTm2', 'PEMS03', 'PEMSBAY', 'Solar']
result = {}

for ds in datasets:
    hits = [d for d in os.listdir(CKPT)
            if d.startswith(ds + '_MixFLinear_336_96_MixFLinear_')]
    if not hits:
        print(ds, 'NO CHECKPOINT'); continue
    path = os.path.join(CKPT, hits[0], 'checkpoint.pth')
    try:
        ckpt = torch.load(path, map_location='cpu', weights_only=False)
    except Exception as e:
        print(ds, 'LOAD FAIL', e); continue
    if isinstance(ckpt, dict) and 'f_gate_r' in ckpt:
        keys = list(ckpt.keys())
        gate_r = torch.sigmoid(ckpt['f_gate_r']).detach().cpu().numpy()
        gate_i = torch.sigmoid(ckpt['f_gate_i']).detach().cpu().numpy()
        extra = {}
        for k in ('g_freq', 'g_pa', 'g_time'):
            if k in ckpt:
                v = ckpt[k].detach().cpu()
                extra[k] = torch.sigmoid(v).numpy().tolist() if k != 'g_time' else torch.softmax(v, dim=-1).numpy().tolist()
    else:
        # maybe raw state_dict
        sd = ckpt.get('model_state_dict', ckpt)
        keys = list(sd.keys()) if isinstance(sd, dict) else []
        gr = sd.get('f_gate_r')
        if gr is None:
            # search for gate-like keys
            cand = [k for k in keys if 'gate' in k.lower()]
            print(ds, 'no f_gate_r; gate-like keys:', cand[:10])
            gate_r = gate_i = None
        else:
            gate_r = torch.sigmoid(gr).detach().cpu().numpy()
            gate_i = torch.sigmoid(sd['f_gate_i']).detach().cpu().numpy()
        extra = {}
    if gate_r is not None:
        result[ds] = {
            'gate_r': np.round(gate_r.astype(np.float64), 5).tolist(),
            'gate_i': np.round(gate_i.astype(np.float64), 5).tolist(),
            'n_bins': int(len(gate_r)),
            'mean_r': round(float(gate_r.mean()), 4),
            'mean_i': round(float(gate_i.mean()), 4),
            'extra': extra,
        }
        print(ds, 'n_bins', len(gate_r), 'mean_r', round(float(gate_r.mean()), 4),
              'mean_i', round(float(gate_i.mean()), 4))
    else:
        print(ds, 'NO GATE TENSOR, keys sample:', keys[:15])

with open('/tmp/fptg_gates.json', 'w') as f:
    json.dump(result, f)
print('SAVED /tmp/fptg_gates.json with', len(result), 'datasets')
