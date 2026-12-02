
import subprocess, sys, re, os
from datetime import datetime
PYTHON="/home/vipuser/anaconda3/bin/python"
WORK_DIR="/home/project/FilterNet"
S,L,EP,PA,LR=336,48,15,5,0.001
PL=[48,96,192,336,720]
MODELS=["MixFLinear","PaiFilter","DLinear","RLinear","GLinear","FITS","MixLinear"]
all_res={}
for model in MODELS:
    res={}
    for pl in PL:
        mid="PEMS03_"+model+"_336_"+str(pl)
        print(model+" PEMS03 P="+str(pl))
        sys.stdout.flush()
        cmd=[PYTHON,"-u","run.py","--task_name","long_term_forecast","--is_training","1","--root_path","./dataset/","--data_path","PEMS03.csv","--model_id",mid,"--model",model,"--data","custom","--features","M","--enc_in","358","--seq_len",str(S),"--label_len",str(L),"--pred_len",str(pl),"--hidden_size","256","--train_epochs",str(EP),"--batch_size","16","--patience",str(PA),"--learning_rate",str(LR),"--des","Exp","--itr","1"]
        r=subprocess.run(cmd,cwd=WORK_DIR,capture_output=True,text=True,timeout=7200)
        mse_m=re.search(r"mse:([0-9.]+)",r.stdout+r.stderr)
        mae_m=re.search(r"mae:([0-9.]+)",r.stdout+r.stderr)
        if mse_m and mae_m:
            mse,mae=float(mse_m.group(1)),float(mae_m.group(1))
            res[pl]=(mse,mae)
            print("RESULT: MSE="+str(round(mse,6))+" MAE="+str(round(mae,6)))
        sys.stdout.flush()
    all_res[model]=res

# Save
sp=os.path.join(WORK_DIR,"result_PEMS03.txt")
sep="="*140
ORDER=["PaiFilter","MixFLinear","DLinear","RLinear","GLinear","FITS","MixLinear"]
with open(sp,"w") as f:
    f.write(sep+chr(10))
    f.write("PEMS03 Dataset - All Models MSE/MAE"+chr(10))
    f.write("Date: "+datetime.now().strftime("%Y-%m-%d %H:%M:%S")+chr(10))
    f.write("Input L="+str(S)+", lr="+str(LR)+", epochs="+str(EP)+", enc_in=358, batch=16"+chr(10))
    f.write(sep+chr(10)+chr(10))
    for mn,mi in [("MSE",0),("MAE",1)]:
        f.write("--- "+mn+" (BEST **) ---"+chr(10)+chr(10))
        hdr="{:<6}".format("Pred")
        for m in ORDER: hdr+="{:<20}".format(m.replace("MixFLinear","MF"))
        f.write(hdr+chr(10)); f.write("-"*(6+21*len(ORDER))+chr(10))
        for pl in PL:
            vals=[(m,all_res[m][pl][mi]) for m in ORDER]
            best_val=min(v[1] for v in vals)
            row="{:<6} ".format(pl)
            for m in ORDER:
                v=all_res[m][pl][mi]
                row+=("**{:<18.6f}** ".format(v) if v==best_val else "{:<20.6f} ".format(v))
            f.write(row+chr(10))
        f.write(chr(10))
print("Saved: "+sp)
print("PEMS03_DONE")
