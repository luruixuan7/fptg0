# Provenance

## Source

| | |
|---|---|
| host | `223.109.239.11:13232` |
| remote path | `/home/project/mixf1` (12 GB, newest file 2026-11-09) |
| predecessor | `/home/project/FilterNet` (7.4 GB, newest 2026-10-19) |
| copied | 2026-12-02 |

The two remote directories hold a byte-identical `models/MixFLinear.py`
(md5 `7c7f1ca6d40fb34ba1d7fa8150f8bbda`); `mixf1` is the later working copy. It is the one the paper's
numbers come from: its `fig_mse_data.json` is identical to the copy kept in `fin2/server_src`, and its
Electricity row at 48 steps reproduces the paper's table digit for digit. That file is `results/
main_grid_mse.json` here.

The lookback-96 aggregates (`results/lookback96*`) were taken from the local `../FPTG` folder, which is
where that sweep was summarised; the remote `mixf1/L96/` holds only the launchers and progress logs of that
sweep, which were not kept.

## How the copy was made

One tar archive on the server, pulled over SFTP:

| | |
|---|---|
| archive | `/tmp/project3_mixf1.tgz`, 18,272,491 bytes |
| md5 remote / local | `57f6177c4a331aeb0b2e49e04f70c0dc` (identical) |
| spot checks against the server | 5 of 5 files match |

Two files needed a second pass, both because of the Windows `tar` rather than the data: `requirements.txt`,
which the extractor refused to create, and the experiment report, whose filename was not ASCII and arrived
mangled. Both were fetched again over SFTP; the report is `experiment_report_zh.txt` (27,555 bytes, the
size of the remote original).

## What this space leaves out, and why

The first copy kept everything that was not a checkpoint. It was then cut back to what the paper actually
uses, so the tree now has four folders:

| left out | size | why |
|---|---|---|
| `checkpoints/` | 7.6 GB | weights; a run is reproducible from the code and the recorded settings |
| `test_results/` | 2.9 GB, 168,370 files | one prediction plot per window; nothing in the paper reads them |
| `fig6_experiments/checkpoints/` | 54 MB | the six `.pth` files; their gate dumps are kept in `results/gates_fig6/` |
| `results/` on the server | 986 empty directories | a skeleton left by the launcher |
| `tsf_baselines/` | 8.4 MB, 899 files | the vendored Time-Series-Library; the paper quotes those four baselines rather than re-running them |
| `log_*.txt` | 3.5 MB | per-epoch training logs, an intermediate |
| `result_*.txt` | 122 KB | per-model dumps of the July sweep, superseded by `main_grid_mse.json` |
| all fourteen dataset files | 658 MB | public benchmarks; `dataset/DESCRIPTION.md` gives the size, columns, rows and md5 of each, so a download can be verified before a rerun |
| rendered analysis PNGs | 5 MB | the figures ship with the paper; the JSON they were drawn from is kept |
| `experiment_report_zh.txt` | 27 KB | the working notes written during the experiments, in Chinese; this space is English-only, so the report is not included |

## What to check after a restore

```
md5sum -c MANIFEST.csv     # or a single file:
dataset/ETTh1.csv                       8381763947c85f4be6ac456c508460d6
results/main_grid_mse.json              d08dbccddcef...   (Electricity, "48" == the paper's row)
```
