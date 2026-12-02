# fig6_experiments - Figure 6 (Learned frequency gates) raw data
# Created 2026-08-26: retrained FPTG-Net (MixFLinear) at P=96 for the 6 Figure-6 datasets
# because the per-bin gate data did not exist anywhere on the server.
# Code: run.py + models/MixFLinear.py (same as the paper experiments).
# Files:
#   checkpoints/  - trained model checkpoints (one dir per dataset, checkpoint.pth contains f_gate_r/f_gate_i)
#   gate_data/    - extracted gate curves: sigma(f_gate_r), sigma(f_gate_i) per frequency bin (169 bins)
#   train.log     - full training log
# Retrained gate means (sigma): ETTh2 0.500/0.500, ETTm1 0.498/0.497, ETTm2 0.499/0.499,
#   PEMS-BAY 0.494/0.496, PEMS03 0.496/0.493, Solar 0.486/0.486
