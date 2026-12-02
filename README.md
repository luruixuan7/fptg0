# FPTG - the project space behind the paper

The code and the aggregated numbers of the earlier version of the paper (`../fin2/main.tex`), the one
evaluated on the general long-term forecasting benchmarks.

Four folders, nothing else.

## One model, two names

**`MixFLinear` is `FPTG`.** The paper calls the model FPTG; the file that implements it is
`code/models/MixFLinear.py`. Nothing was renamed between the code and the paper, and nothing here is a
variant of it except the ablations listed below. Every log, result file and gate dump in this space is
labelled `MixFLinear` because that is the name the runs were launched under, so a file that says
`MixFLinear` is FPTG, not a different model.

| where | name used |
|---|---|
| the paper `../fin2/main.tex` | `FPTG` |
| `code/models/MixFLinear.py` | `MixFLinear` (the class inside is `Model`) |
| `results/main_grid_mse.json`, `results/ablation.txt` | `MF`, `MixFLinear` |
| the ablation variants | `MixFLinear_noPhase`, `_noFiLM`, `_singlePred`, `_shallowFreq`, `_freqOnly`, `_freqRetain_025/050/075`, `_depth1/2/4/5` |

The five early variants in that list are the columns of the ablation tables in the paper: `noPhase`
removes the phase branch, `noFiLM` the FiLM conditioning, `singlePred` the three prediction heads,
`shallowFreq` the deep spectral stack, and `freqOnly` the temporal branch.

## `code/` - the model library

`models/` holds 37 modules: `MixFLinear.py`, which is FPTG; its ten ablation variants (`_noPhase`,
`_noFiLM`, `_freqOnly`, `_freqRetain_025/050/075`, `_shallowFreq`, `_singlePred`, `_depth1/2/4/5`); the
seven self-run baselines of the paper (`PaiFilter`, `DLinear`, `RLinear`, `GLinear`, `FITS`, `MixLinear`,
plus `iTransformer`); and the four Transformer baselines with their TSF wrappers. `layers/`,
`data_provider/`, `utils/` and `exp/` are the library it imports. `run.py` is the entry point.

## `scripts/` - what you run

`run_ablation*.py` and `run_pems03.py` are the sweeps. `launchers/` holds one shell file per model and
benchmark. The remaining scripts turn run output into the paper's tables and figures: `parse_hparam.py`
for the sensitivity tables, `tools_gen_ablation.py` and `tools_gen_contrast.py` for the ablation and
comparison tables, `model_analysis.py` for the spectral and gate analysis, `redraw_figures.py` and
`analysis_viz.py` for the figures. The `fptg_server_*.py`, `dump_figdata.py` and `remote_phase_*.py`
scripts are the ones that were run on the server to dump gate values and figure data.

## `results/` - the aggregated numbers, one file per group of tables

| file | what it backs |
|---|---|
| `main_grid_mse.json` | the MSE table and everything derived from it: 11 benchmarks x 5 horizons x 7 models |
| `ablation.txt` | the ablation tables at 48 and 336 steps and the ablation mean rank |
| `phase_gains.json` | the learned phase gains behind the gate table |
| `gates_fig6/` | per-sensor gate dumps of the six retrained checkpoints |
| `lookback96.json`, `lookback96_table.tex` | the lookback-96 comparison against the quoted Transformer baselines |
| `lookback96_vs_transformers.json`, `lookback96_tf_baselines.json` | the same comparison, per model |
| `analysis_figures/` | the data behind the spectral, drift, heterogeneity and contribution figures |

`main_grid_mse.json` is the file to trust for any number in the paper: its Electricity row at 48 steps is
`0.107627, 0.118791, 0.124845, 0.128424, 0.114370, 0.174260, 0.135057`, exactly the row printed in the tab.

The `lookback96` files are the paper's second protocol: the same models retrained at `L=96` instead of
`L=336`, because the Transformer papers quote their numbers at `L=96`, so a like-for-like comparison needs
that lookback. That is all the "L96" in this space means.

## `dataset/` - the benchmarks

No benchmark file is shipped. `dataset/DESCRIPTION.md` lists all fourteen with size, columns, rows and the
md5 of the exact copies the runs used, so a fresh download can be checked before a rerun. Put them back
under `dataset/` and `code/data_provider/data_factory.py` will pick them up from `--root_path`.

## Running one cell

```
cd code
python run.py --task_name long_term_forecast --is_training 1 --root_path ../dataset/ \
  --data_path ETTh1.csv --model_id ETTh1_MixFLinear_336_96 --model MixFLinear --data custom \
  --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 96 \
  --d_model 256 --d_ff 1024 --e_layers 2 --n_heads 8 --train_epochs 15 --patience 5 \
  --learning_rate 0.001 --batch_size 32 --des fptg --itr 1
```

`PROVENANCE.md` records where this space came from and what was deliberately left out. `MANIFEST.csv`
lists every file with its size and md5.
