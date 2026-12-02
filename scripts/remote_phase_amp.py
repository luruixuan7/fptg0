# -*- coding: utf-8 -*-
"""
remote_phase_amp.py -- dump the learned phase-amplitude modulation from the
trained checkpoints, so the figure can be drawn locally from real weights.

The Phase-Advancement Branch applies, per frequency bin,
        1 + alpha * tanh(a),      a learned,  alpha = 0.1 + 0.4*T/L
on top of the analytic rotation e^{j*2*pi*k*T/L}.  'a' is initialised at zero,
so any departure from zero is something training chose.

This is the branch's empirical signature that does NOT depend on a contested
alignment metric:
  * where the learned modulation is negligible, a pure phase rotation suffices;
  * where it is substantial, the component amplitudes genuinely vary and the
    branch must correct them.

Note the caveat recorded with the figure: gate values from this same training run
sit at their 0.5 initialisation (its frequency gates are 0.486-0.500, against
0.76-0.85 for the paper's Figure-6 run), so gates are NOT used as evidence here.
"""
import glob
import json
import os

import numpy as np
import torch

CKPT = '/home/project/mixf1/fig6_experiments/checkpoints'
OUT = '/home/project/mixf1/phase_amp.json'
L, T = 336, 96
ALPHA = 0.1 + 0.4 * T / L


def main():
    res = {'alpha': ALPHA, 'L': L, 'T': T, 'datasets': {}}
    for d in sorted(glob.glob(os.path.join(CKPT, '*'))):
        p = os.path.join(d, 'checkpoint.pth')
        if not os.path.isfile(p):
            continue
        name = os.path.basename(d).split('_')[0]
        sd = torch.load(p, map_location='cpu')
        if isinstance(sd, dict) and 'state_dict' in sd:
            sd = sd['state_dict']
        a = None
        for k, v in sd.items():
            if k.endswith('phase_amp'):
                a = v.detach().cpu().numpy().ravel()
        if a is None:
            continue
        gain = 1.0 + ALPHA * np.tanh(a)          # per frequency bin
        res['datasets'][name] = {
            'a': [float(x) for x in a],
            'a_abs_mean': float(np.abs(a).mean()),
            'a_abs_max': float(np.abs(a).max()),
            'gain_min': float(gain.min()),
            'gain_max': float(gain.max()),
            'gain_span': float(gain.max() - gain.min()),
            'n_bins': int(len(a)),
        }
        print('%-10s bins=%3d  |a|mean=%.4f  |a|max=%.4f  gain in [%.3f, %.3f]'
              % (name, len(a), np.abs(a).mean(), np.abs(a).max(),
                 gain.min(), gain.max()))
    with open(OUT, 'w') as f:
        json.dump(res, f, indent=1)
    print('\nsaved', OUT)


if __name__ == '__main__':
    main()
