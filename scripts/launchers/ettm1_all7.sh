#!/bin/bash
# ETTm1 experiments: 7 models x 5 pred_lens
# L=336, epochs=15, lr=0.001, batch_size=32
cd /home/project/FilterNet

echo "=== ETTm1: MixFLinear ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_MixFLinear_336_48 --model MixFLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_MixFLinear_336_96 --model MixFLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_MixFLinear_336_192 --model MixFLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_MixFLinear_336_336 --model MixFLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_MixFLinear_336_720 --model MixFLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

echo "=== ETTm1: PaiFilter ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_PaiFilter_336_48 --model PaiFilter --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_PaiFilter_336_96 --model PaiFilter --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_PaiFilter_336_192 --model PaiFilter --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_PaiFilter_336_336 --model PaiFilter --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_PaiFilter_336_720 --model PaiFilter --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

echo "=== ETTm1: DLinear ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_DLinear_336_48 --model DLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_DLinear_336_96 --model DLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_DLinear_336_192 --model DLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_DLinear_336_336 --model DLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_DLinear_336_720 --model DLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

echo "=== ETTm1: RLinear ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_RLinear_336_48 --model RLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_RLinear_336_96 --model RLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_RLinear_336_192 --model RLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_RLinear_336_336 --model RLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_RLinear_336_720 --model RLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

echo "=== ETTm1: GLinear ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_GLinear_336_48 --model GLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_GLinear_336_96 --model GLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_GLinear_336_192 --model GLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_GLinear_336_336 --model GLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_GLinear_336_720 --model GLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

echo "=== ETTm1: FITS ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_FITS_336_48 --model FITS --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_FITS_336_96 --model FITS --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_FITS_336_192 --model FITS --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_FITS_336_336 --model FITS --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_FITS_336_720 --model FITS --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

echo "=== ETTm1: MixLinear ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_MixLinear_336_48 --model MixLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_MixLinear_336_96 --model MixLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_MixLinear_336_192 --model MixLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_MixLinear_336_336 --model MixLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTm1.csv --model_id ETTm1_MixLinear_336_720 --model MixLinear --data ETTm1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

echo "All ETTm1 experiments done!"
