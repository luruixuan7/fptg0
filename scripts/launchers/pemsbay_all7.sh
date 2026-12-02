#!/bin/bash
# PEMS-BAY experiments: 7 models x 5 pred_lens
# L=336, epochs=15, lr=0.001, batch_size=16 (325 channels)
cd /home/project/FilterNet

echo "============================================"
echo "PEMS-BAY Benchmark: 7 models x 5 pred_lens"
echo "Start: $(date)"
echo "============================================"

# ==================== 1. MixFLinear ====================
echo "=== MixFLinear ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_MixFLinear_336_48 --model MixFLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_MixFLinear_336_96 --model MixFLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_MixFLinear_336_192 --model MixFLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_MixFLinear_336_336 --model MixFLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_MixFLinear_336_720 --model MixFLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

# ==================== 2. PaiFilter ====================
echo "=== PaiFilter ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_PaiFilter_336_48 --model PaiFilter --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_PaiFilter_336_96 --model PaiFilter --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_PaiFilter_336_192 --model PaiFilter --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_PaiFilter_336_336 --model PaiFilter --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_PaiFilter_336_720 --model PaiFilter --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

# ==================== 3. DLinear ====================
echo "=== DLinear ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_DLinear_336_48 --model DLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_DLinear_336_96 --model DLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_DLinear_336_192 --model DLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_DLinear_336_336 --model DLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_DLinear_336_720 --model DLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

# ==================== 4. RLinear ====================
echo "=== RLinear ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_RLinear_336_48 --model RLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_RLinear_336_96 --model RLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_RLinear_336_192 --model RLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_RLinear_336_336 --model RLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_RLinear_336_720 --model RLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

# ==================== 5. GLinear ====================
echo "=== GLinear ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_GLinear_336_48 --model GLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_GLinear_336_96 --model GLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_GLinear_336_192 --model GLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_GLinear_336_336 --model GLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_GLinear_336_720 --model GLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

# ==================== 6. FITS ====================
echo "=== FITS ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_FITS_336_48 --model FITS --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_FITS_336_96 --model FITS --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_FITS_336_192 --model FITS --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_FITS_336_336 --model FITS --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_FITS_336_720 --model FITS --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

# ==================== 7. MixLinear ====================
echo "=== MixLinear ==="
/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_MixLinear_336_48 --model MixLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 48 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_MixLinear_336_96 --model MixLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 96 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_MixLinear_336_192 --model MixLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 192 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_MixLinear_336_336 --model MixLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 336 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

/home/vipuser/anaconda3/bin/python -u run.py --task_name long_term_forecast --is_training 1 --root_path ./dataset/ --data_path PEMS-BAY.csv --model_id PEMSBAY_MixLinear_336_720 --model MixLinear --data custom --features M --enc_in 325 --seq_len 336 --label_len 48 --pred_len 720 --hidden_size 256 --train_epochs 15 --batch_size 16 --patience 5 --learning_rate 0.001 --des Exp --itr 1

echo "============================================"
echo "All PEMS-BAY experiments done!"
echo "End: $(date)"
echo "============================================"
