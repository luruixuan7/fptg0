# -*- coding: utf-8 -*-
"""Retrain FPTG-Net (MixFLinear) at P=96 on the 6 Figure-6 datasets to regenerate
the learned frequency gates sigma(f_gate_r), sigma(f_gate_i) from raw model parameters.
Outputs: /home/project/mixf1/fig6_experiments/checkpoints/  and  .../gate_data/
"""
import os
import subprocess
import json
import torch

BASE = '/home/project/mixf1'
PY = '/home/vipuser/anaconda3/bin/python'
CKPT_ROOT = os.path.join(BASE, 'fig6_experiments', 'checkpoints')
GATE_DIR = os.path.join(BASE, 'fig6_experiments', 'gate_data')
os.makedirs(CKPT_ROOT, exist_ok=True)
os.makedirs(GATE_DIR, exist_ok=True)

TASKS = [
    # (data_path, data_name, enc_in, batch_size, model_id)
    ('ETTh2.csv',    'ETTh2',   7,   32, 'ETTh2_MixFLinear_336_96_fig6'),
    ('ETTm1.csv',    'ETTm1',   7,   32, 'ETTm1_MixFLinear_336_96_fig6'),
    ('ETTm2.csv',    'ETTm2',   7,   32, 'ETTm2_MixFLinear_336_96_fig6'),
    ('solar.csv',    'custom',  137, 32, 'Solar_MixFLinear_336_96_fig6'),
    ('PEMS03.csv',   'custom',  358, 16, 'PEMS03_MixFLinear_336_96_fig6'),
    ('PEMS-BAY.csv', 'custom',  325, 16, 'PEMSBAY_MixFLinear_336_96_fig6'),
]

def find_ckpt(model_id):
    for d in os.listdir(CKPT_ROOT):
        if d.startswith(model_id):
            return os.path.join(CKPT_ROOT, d, 'checkpoint.pth')
    return None

for data_path, data_name, enc_in, bs, mid in TASKS:
    cmd = [PY, '-u', 'run.py', '--task_name', 'long_term_forecast', '--is_training', '1',
           '--root_path', './dataset/', '--data_path', data_path, '--model_id', mid,
           '--model', 'MixFLinear', '--data', data_name, '--features', 'M',
           '--enc_in', str(enc_in), '--seq_len', '336', '--label_len', '48',
           '--pred_len', '96', '--hidden_size', '256', '--train_epochs', '15',
           '--batch_size', str(bs), '--patience', '5', '--learning_rate', '0.001',
           '--des', 'Exp', '--itr', '1', '--checkpoints', CKPT_ROOT]
    print('>>> training', mid, flush=True)
    r = subprocess.run(cmd, cwd=BASE)
    print('>>> training exit code', r.returncode, flush=True)

    ckpt_path = find_ckpt(mid)
    if ckpt_path is None:
        print('>>> NO CHECKPOINT for', mid, flush=True)
        continue
    ckpt = torch.load(ckpt_path, map_location='cpu', weights_only=False)
    if 'f_gate_r' not in ckpt:
        print('>>> no f_gate_r in', mid, flush=True)
        continue
    gate_r = torch.sigmoid(ckpt['f_gate_r']).detach().cpu().numpy().astype(float)
    gate_i = torch.sigmoid(ckpt['f_gate_i']).detach().cpu().numpy().astype(float)
    out = {
        'dataset': mid.split('_')[0],
        'n_bins': int(len(gate_r)),
        'gate_r': [round(float(v), 5) for v in gate_r],
        'gate_i': [round(float(v), 5) for v in gate_i],
        'mean_r': round(float(gate_r.mean()), 4),
        'mean_i': round(float(gate_i.mean()), 4),
    }
    with open(os.path.join(GATE_DIR, mid + '.json'), 'w') as f:
        json.dump(out, f, indent=2)
    print('>>> saved gates for', mid, 'mean_r', out['mean_r'], 'mean_i', out['mean_i'], flush=True)

print('ALL DONE', flush=True)
