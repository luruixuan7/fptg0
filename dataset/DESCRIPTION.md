# Datasets

No benchmark file ships with this repository. All fourteen are public and are listed below with the
size, the column count, the number of time steps and the md5 of the exact copies the runs used, so a
fresh download can be checked against them before a rerun. Each row of a file is one time step and the
first column is the timestamp; the last column is the target series (`OT`).

| file | size | columns | rows | md5 |
|---|---|---|---|---|
| `PEMS07.csv` | 145.5 MB | 884 | 28225 | `0bacba3c59ecce502edbfd7a311947a3` |
| `traffic.csv` | 136.5 MB | 863 | 17545 | `a62d8f2cd2c6acaaaa6f7aa819e378c0` |
| `electricity.csv` | 95.6 MB | 322 | 26305 | `a1973ba4f4bed84136013ffa1ca27dc8` |
| `PEMS-BAY.csv` | 85.7 MB | 326 | 52117 | `07182ff216212f0f90964af1f5406829` |
| `PEMS03.csv` | 52.7 MB | 359 | 26209 | `5aafea4ec168031645958828f1674d12` |
| `solar.csv` | 40.7 MB | 138 | 52561 | `e1812f334a32cd764eddc7656d54eb27` |
| `PEMS04.csv` | 29.9 MB | 308 | 16993 | `e5411c3f84e5fafba8dfc9c5b2082fca` |
| `PEMS08.csv` | 17.8 MB | 171 | 17857 | `87486f2eb18bff63525b38401bb54268` |
| `ETTm1.csv` | 10.4 MB | 8 | 69681 | `82d6bd89109c63d075d99c1077b33f38` |
| `ETTm2.csv` | 9.7 MB | 8 | 69681 | `7687e47825335860bf58bccb31be0c56` |
| `weather.csv` | 7.2 MB | 22 | 52697 | `2e79e5e4c921d3542684c4a34c6748b4` |
| `ETTh1.csv` | 2.6 MB | 8 | 17421 | `8381763947c85f4be6ac456c508460d6` |
| `ETTh2.csv` | 2.4 MB | 8 | 17421 | `51a229a3fc13579dd939364fefe9c7ab` |
| `exchange_rate.csv` | 0.6 MB | 9 | 7588 | `2fc11972378a4c8817c1adfdde522bf9` |

Where they come from: the ETT and Weather files are the release of the Time-Series-Library (Informer,
Autoformer, FEDformer and their successors), `exchange_rate.csv` and `solar.csv` the same release,
`electricity.csv` and `traffic.csv` the Autoformer distribution of the Electricity and Traffic
benchmarks, and the five PEMS files the California Department of Transportation archive as redistributed
for the PEMS03/04/07/08 and PEMS-BAY studies.

Put them back under `dataset/` before running anything; `code/data_provider/data_factory.py` reads them
from `--root_path`.
