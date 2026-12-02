#!/bin/bash
# Exchange experiments: 8 models x 5 pred_lens
# L=336, epochs=15, lr=0.001
cd /home/project/FilterNet

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_PaiFilter_336_48 --model PaiFilter --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_PaiFilter_336_96 --model PaiFilter --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_PaiFilter_336_192 --model PaiFilter --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_PaiFilter_336_336 --model PaiFilter --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_PaiFilter_336_720 --model PaiFilter --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FTFLinear_336_48 --model FTFLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FTFLinear_336_96 --model FTFLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FTFLinear_336_192 --model FTFLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FTFLinear_336_336 --model FTFLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FTFLinear_336_720 --model FTFLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FTFLinear_L6_336_48 --model FTFLinear_L6 --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FTFLinear_L6_336_96 --model FTFLinear_L6 --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FTFLinear_L6_336_192 --model FTFLinear_L6 --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FTFLinear_L6_336_336 --model FTFLinear_L6 --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FTFLinear_L6_336_720 --model FTFLinear_L6 --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_DLinear_336_48 --model DLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_DLinear_336_96 --model DLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_DLinear_336_192 --model DLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_DLinear_336_336 --model DLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_DLinear_336_720 --model DLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_RLinear_336_48 --model RLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_RLinear_336_96 --model RLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_RLinear_336_192 --model RLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_RLinear_336_336 --model RLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_RLinear_336_720 --model RLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_GLinear_336_48 --model GLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_GLinear_336_96 --model GLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_GLinear_336_192 --model GLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_GLinear_336_336 --model GLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_GLinear_336_720 --model GLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FITS_336_48 --model FITS --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FITS_336_96 --model FITS --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FITS_336_192 --model FITS --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FITS_336_336 --model FITS --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_FITS_336_720 --model FITS --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_MixLinear_336_48 --model MixLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_MixLinear_336_96 --model MixLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_MixLinear_336_192 --model MixLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_MixLinear_336_336 --model MixLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path exchange_rate.csv --model_id Exchange_MixLinear_336_720 --model MixLinear --data custom --features M --enc_in 8 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 32 --patience 5 --learning_rate 0.001 --des Exp --itr 1

