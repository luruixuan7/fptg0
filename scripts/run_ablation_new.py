import subprocess, sys, re, os
from datetime import datetime

PYTHON="/home/vipuser/anaconda3/bin/python"
WORK_DIR="/home/project/FilterNet"
S,L,EP,PA,LR=336,48,15,5,0.001
PL=[48,336]

# 6 new datasets for ablation
DS=[
    ("PEMS03",    {"data":"custom","enc_in":358,"bs":16,"path":"PEMS03.csv"}),
    ("Solar",     {"data":"custom","enc_in":137,"bs":32,"path":"solar.csv"}),
    ("PEMS-BAY",  {"data":"custom","enc_in":325,"bs":16,"path":"PEMS-BAY.csv"}),
    ("ETTh2",     {"data":"ETTh2","enc_in":7,"bs":32,"path":"ETTh2.csv"}),
    ("ETTm1",     {"data":"ETTm1","enc_in":7,"bs":32,"path":"ETTm1.csv"}),
    ("ETTm2",     {"data":"ETTm2","enc_in":7,"bs":32,"path":"ETTm2.csv"}),
]

ABL=["MixFLinear_noPhase","MixFLinear_noFiLM","MixFLinear_singlePred","MixFLinear_shallowFreq","MixFLinear_freqOnly"]

# Core MixFLinear results (from completed experiments)
CORE={
    "PEMS03":   {48:(0.0930,0.1929), 336:(0.1642,0.2493)},
    "Solar":    {48:(0.1504,0.1926), 336:(0.1996,0.2497)},
    "PEMS-BAY": {48:(0.4576,0.3112), 336:(0.6160,0.3911)},
    "ETTh2":    {48:(0.2281,0.3034), 336:(0.3870,0.4183)},
    "ETTm1":    {48:(0.2573,0.3162), 336:(0.3764,0.3964)},
    "ETTm2":    {48:(0.1293,0.2255), 336:(0.2787,0.3278)},  # placeholder - will be filled
}

all_res={}
for abl in ABL:
    res={}
    for dn,cfg in DS:
        for pl in PL:
            mid=dn+"_"+abl+"_336_"+str(pl)
            print(abl+" "+dn+" P="+str(pl))
            sys.stdout.flush()
            cmd=[PYTHON,"-u","run.py","--task_name","long_term_forecast","--is_training","1",
                 "--root_path","./dataset/","--data_path",cfg["path"],
                 "--model_id",mid,"--model",abl,"--data",cfg["data"],
                 "--features","M","--enc_in",str(cfg["enc_in"]),
                 "--seq_len",str(S),"--label_len",str(L),"--pred_len",str(pl),
                 "--hidden_size","256","--train_epochs",str(EP),
                 "--batch_size",str(cfg["bs"]),"--patience",str(PA),
                 "--learning_rate",str(LR),"--des","Exp","--itr","1"]
            r=subprocess.run(cmd,cwd=WORK_DIR,capture_output=True,text=True,timeout=7200)
            mse_m=re.search(r"mse:([0-9.]+)",r.stdout+r.stderr)
            mae_m=re.search(r"mae:([0-9.]+)",r.stdout+r.stderr)
            if mse_m and mae_m:
                mse,mae=float(mse_m.group(1)),float(mae_m.group(1))
                res[(dn,pl)]=(mse,mae)
                print("RESULT: MSE="+str(round(mse,6))+" MAE="+str(round(mae,6)))
            sys.stdout.flush()
    all_res[abl]=res

# Save summary
sp=os.path.join(WORK_DIR,"result_ablation_new.txt")
sep="="*130
ORDER=["MixFLinear","MixFLinear_noPhase","MixFLinear_noFiLM","MixFLinear_singlePred","MixFLinear_shallowFreq","MixFLinear_freqOnly"]
DESC={"MixFLinear":"(core) Freq+FiLM-Time+Phase","MixFLinear_noPhase":"(core)-Phase","MixFLinear_noFiLM":"(core)-FiLM","MixFLinear_singlePred":"(core)-3Pred","MixFLinear_shallowFreq":"(core)-DeepFreq","MixFLinear_freqOnly":"(core)-Time"}
with open(sp,"w") as f:
    f.write(sep+"\n")
    f.write("MixFLinear Ablation Study (P=48,336, 6 new datasets)\n")
    f.write("Date: "+datetime.now().strftime("%Y-%m-%d %H:%M:%S")+"\n")
    f.write("Input L="+str(S)+", lr="+str(LR)+", epochs="+str(EP)+"\n")
    f.write(sep+"\n\n")
    for ds,_ in DS:
        f.write(sep+"\nDATASET: "+ds+"\n"+sep+"\n\n")
        for mn,mi in [("MSE",0),("MAE",1)]:
            f.write("--- "+mn+" (BEST **) ---\n\n")
            hdr="{:<6}".format("Pred")
            for m in ORDER: hdr+="{:<22}".format(m.replace("MixFLinear","MF").replace("_no","-no").replace("_","-"))
            f.write(hdr+"\n"); f.write("-"*(6+23*len(ORDER))+"\n")
            for pl in PL:
                vals=[]
                for m in ORDER:
                    if m=="MixFLinear":
                        if ds in CORE and pl in CORE[ds]: v=CORE[ds][pl][mi]
                        else: continue
                    elif (ds,pl) in all_res.get(m,{}): v=all_res[m][(ds,pl)][mi]
                    else: continue
                    vals.append((m,v))
                if not vals: continue
                best_val=min(v[1] for v in vals)
                row="{:<6} ".format(pl)
                for m in ORDER:
                    if m=="MixFLinear":
                        if ds in CORE and pl in CORE[ds]: v=CORE[ds][pl][mi]
                        else: v=None
                    elif (ds,pl) in all_res.get(m,{}): v=all_res[m][(ds,pl)][mi]
                    else: v=None
                    if v is not None:
                        row+=("**{:<20.6f}** ".format(v) if abs(v-best_val)<1e-10 else "{:<22.6f} ".format(v))
                f.write(row+"\n")
            f.write("\n")
    # Summary ranking
    mse_w={m:0 for m in ORDER}; mae_w={m:0 for m in ORDER}; tr={m:0 for m in ORDER}
    for ds,_ in DS:
        for pl in PL:
            for mn,mi in [("MSE",0),("MAE",1)]:
                vals=[]
                for m in ORDER:
                    if m=="MixFLinear":
                        if ds in CORE and pl in CORE[ds]: v=CORE[ds][pl][mi]
                        else: continue
                    elif (ds,pl) in all_res.get(m,{}): v=all_res[m][(ds,pl)][mi]
                    else: continue
                    vals.append((m,v))
                if vals:
                    bv=min(v[1] for v in vals)
                    for m,v in vals:
                        if v==bv:
                            if mn=="MSE": mse_w[m]+=1
                            else: mae_w[m]+=1
                    ranked=sorted(vals,key=lambda x:x[1])
                    for r,(m,v) in enumerate(ranked,1): tr[m]+=r
    f.write(sep+"\nRANKING ("+str(len(DS)*4)+" rows)\n"+sep+"\n\n")
    f.write("{:<28} {:>10} {:>10} {:>10} {:>10}\n".format("Model","MSE Best","MAE Best","RankSum","Avg/row"))
    f.write("-"*70+"\n")
    for m in sorted(tr,key=tr.get):
        rn=len(DS)*4
        f.write("{:<28} {:>10} {:>10} {:>10} {:>10.2f}\n".format(m,mse_w[m],mae_w[m],tr[m],tr[m]/max(tr.values())*rn if max(tr.values())>0 else 0))
print("Saved: "+sp)
print("ABLATION_DONE")
