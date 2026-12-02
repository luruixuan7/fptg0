# -*- coding: utf-8 -*-
"""
remote_phase_params.py -- inspect what the trained FPTG models actually learned
for the Phase-Advancement Branch.

This is the empirical signature Section 3.5 needs, and it can only be read from
trained weights.  For every checkpoint we report, per dataset:

  phase_weight : sigmoid(g_pa), the per-channel gate that scales the branch's
                 contribution into the output.  0.5 = neutral, >0.5 = the model
                 chose to rely on the phase branch, <0.5 = it suppressed it.
  phase_amp    : the learned amplitude modulation a in R^F.  The branch applies
                 1 + alpha*tanh(a) with alpha = 0.1 + 0.4*T/L.  If |a| stays near
                 its zero initialisation, the branch is a pure rotation.
  g_freq       : sigmoid(g_freq), the per-channel weight on the frequency
                 prediction (reported for completeness).
  phase_linear : the projection after the rotation.  Zero-initialised; if its
                 norm has stayed ~0 the branch never activated.
"""
import glob
import os

import numpy as np
import torch

CKPT = '/home/project/mixf1/fig6_experiments/checkpoints'
L, T = 336, 96


def sig(x):
    return 1.0 / (1.0 + np.exp(-x))


def main():
    print('torch', torch.__version__, '| numpy', np.__version__)
    dirs = sorted(glob.glob(os.path.join(CKPT, '*')))
    print('checkpoints found: %d' % len(dirs))
    print()
    hdr = ('%-10s %8s %8s %10s %10s %10s %10s'
           % ('dataset', 'w_pa', 'min_w', 'max_w', '|a|_mean', '|a|_max',
              'lin_norm'))
    print(hdr)
    print('-' * len(hdr))
    rows = {}
    for d in dirs:
        p = os.path.join(d, 'checkpoint.pth')
        if not os.path.isfile(p):
            continue
        name = os.path.basename(d).split('_')[0]
        sd = torch.load(p, map_location='cpu')
        if isinstance(sd, dict) and 'state_dict' in sd:
            sd = sd['state_dict']
        keys = {k.split('.')[-1]: v for k, v in sd.items()
                if hasattr(v, 'detach')}
        def get(sub):
            for k, v in sd.items():
                if k.endswith(sub):
                    return v.detach().cpu().numpy()
            return None
        w_pa = get('phase_weight')
        amp = get('phase_amp')
        g_fr = get('g_freq')
        lin = [v.detach().cpu().numpy() for k, v in sd.items()
               if 'phase_linear' in k]
        if w_pa is None:
            print('%-10s  no phase params' % name)
            continue
        sw = sig(w_pa.ravel())
        a = np.abs(amp.ravel()) if amp is not None else np.array([np.nan])
        ln = float(np.sqrt(sum((x ** 2).sum() for x in lin))) if lin else np.nan
        rows[name] = dict(w_pa=sw.mean(), a_mean=a.mean(), a_max=a.max(),
                          lin=ln)
        print('%-10s %8.3f %8.3f %8.3f %10.4f %10.4f %10.3f'
              % (name, sw.mean(), sw.min(), sw.max(), a.mean(), a.max(), ln))
    print()
    if rows:
        wp = np.array([v['w_pa'] for v in rows.values()])
        am = np.array([v['a_mean'] for v in rows.values()])
        print('SUMMARY')
        print('  sigmoid(g_pa) mean over datasets : %.3f  (neutral = 0.500)' % wp.mean())
        print('  datasets with w_pa > 0.50        : %d / %d'
              % ((wp > 0.5).sum(), len(wp)))
        print('  |phase_amp| mean over datasets   : %.4f' % am.mean())


if __name__ == '__main__':
    main()
