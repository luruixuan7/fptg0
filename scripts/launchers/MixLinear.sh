#!/bin/bash
# MixLinear: 3 datasets x 5 pred_lens
# L=336, epochs=15, lr=0.001
cd /home/project/FilterNet

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTh1.csv --model_id ETTh1_MixLinear_336_48 --model MixLinear --data ETTh1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTh1.csv --model_id ETTh1_MixLinear_336_96 --model MixLinear --data ETTh1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTh1.csv --model_id ETTh1_MixLinear_336_192 --model MixLinear --data ETTh1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTh1.csv --model_id ETTh1_MixLinear_336_336 --model MixLinear --data ETTh1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path ETTh1.csv --model_id ETTh1_MixLinear_336_720 --model MixLinear --data ETTh1 --features M --enc_in 7 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path electricity.csv --model_id Electricity_MixLinear_336_48 --model MixLinear --data custom --features M --enc_in 321 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path electricity.csv --model_id Electricity_MixLinear_336_96 --model MixLinear --data custom --features M --enc_in 321 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path electricity.csv --model_id Electricity_MixLinear_336_192 --model MixLinear --data custom --features M --enc_in 321 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path electricity.csv --model_id Electricity_MixLinear_336_336 --model MixLinear --data custom --features M --enc_in 321 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path electricity.csv --model_id Electricity_MixLinear_336_720 --model MixLinear --data custom --features M --enc_in 321 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path traffic.csv --model_id Traffic_MixLinear_336_48 --model MixLinear --data custom --features M --enc_in 862 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 8 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path traffic.csv --model_id Traffic_MixLinear_336_96 --model MixLinear --data custom --features M --enc_in 862 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 8 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path traffic.csv --model_id Traffic_MixLinear_336_192 --model MixLinear --data custom --features M --enc_in 862 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 8 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path traffic.csv --model_id Traffic_MixLinear_336_336 --model MixLinear --data custom --features M --enc_in 862 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 8 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path traffic.csv --model_id Traffic_MixLinear_336_720 --model MixLinear --data custom --features M --enc_in 862 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 8 --patience 5 --learning_rate 0.001 --des Exp --itr 1

