
import subprocess, sys, re, os
from datetime import datetime
PYTHON="/home/vipuser/anaconda3/bin/python"
WORK_DIR="/home/project/FilterNet"
S,L,EP,PA,LR=336,48,15,5,0.001
PL=[96,192,720]
DS=[("ETTh1",{"data":"ETTh1","enc_in":7,"bs":32,"path":"ETTh1.csv"}),
    ("Electricity",{"data":"custom","enc_in":321,"bs":16,"path":"electricity.csv"}),
    ("Traffic",{"data":"custom","enc_in":862,"bs":8,"path":"traffic.csv"}),
    ("Weather",{"data":"custom","enc_in":21,"bs":32,"path":"weather.csv"}),
    ("Exchange",{"data":"custom","enc_in":8,"bs":32,"path":"exchange_rate.csv"})]
ABL=["MixFLinear_noPhase","MixFLinear_noFiLM","MixFLinear_singlePred","MixFLinear_shallowFreq","MixFLinear_freqOnly"]
for abl in ABL:
    for dn,cfg in DS:
        for pl in PL:
            mid=dn+"_"+abl+"_336_"+str(pl)
            print(abl+" "+dn+" P="+str(pl))
            sys.stdout.flush()
            cmd=[PYTHON,"-u","run.py","--task_name","long_term_forecast","--is_training","1","--root_path","./dataset/","--data_path",cfg["path"],"--model_id",mid,"--model",abl,"--data",cfg["data"],"--features","M","--enc_in",str(cfg["enc_in"]),"--seq_len",str(S),"--label_len",str(L),"--pred_len",str(pl),"--hidden_size","256","--train_epochs",str(EP),"--batch_size",str(cfg["bs"]),"--patience",str(PA),"--learning_rate",str(LR),"--des","Exp","--itr","1"]
            r=subprocess.run(cmd,cwd=WORK_DIR,capture_output=True,text=True,timeout=7200)
            mse_m=re.search(r"mse:([0-9.]+)",r.stdout+r.stderr)
            mae_m=re.search(r"mae:([0-9.]+)",r.stdout+r.stderr)
            if mse_m and mae_m:
                mse,mae=float(mse_m.group(1)),float(mae_m.group(1))
                print("RESULT: MSE="+str(round(mse,6))+" MAE="+str(round(mae,6)))
            sys.stdout.flush()
print("ABLATION_EXTRA_DONE")
