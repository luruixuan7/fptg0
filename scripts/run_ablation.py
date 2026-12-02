
import subprocess, sys, re, os
from datetime import datetime
PYTHON="/home/vipuser/anaconda3/bin/python"
WORK_DIR="/home/project/FilterNet"
S,L,EP,PA,LR=336,48,15,5,0.001
PL=[48,336]
DS=[("ETTh1",{"data":"ETTh1","enc_in":7,"bs":32,"path":"ETTh1.csv"}),
    ("Electricity",{"data":"custom","enc_in":321,"bs":16,"path":"electricity.csv"}),
    ("Traffic",{"data":"custom","enc_in":862,"bs":8,"path":"traffic.csv"}),
    ("Weather",{"data":"custom","enc_in":21,"bs":32,"path":"weather.csv"}),
    ("Exchange",{"data":"custom","enc_in":8,"bs":32,"path":"exchange_rate.csv"})]
ABL=["MixFLinear_noPhase","MixFLinear_noFiLM","MixFLinear_singlePred","MixFLinear_shallowFreq","MixFLinear_freqOnly"]
# MixFLinear core results already known
CORE={"ETTh1":{48:(0.346883,0.381022),336:(0.448540,0.446930)},"Electricity":{48:(0.107627,0.201723),336:(0.163741,0.256305)},"Traffic":{48:(0.333959,0.235002),336:(0.398875,0.267269)},"Weather":{48:(0.116344,0.160192),336:(0.243051,0.280716)},"Exchange":{48:(0.049373,0.155613),336:(0.375868,0.443177)}}
all_res={}
for abl in ABL:
    res={}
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
                res[(dn,pl)]=(mse,mae)
                print("RESULT: MSE="+str(round(mse,6))+" MAE="+str(round(mae,6)))
            sys.stdout.flush()
    all_res[abl]=res

# Save summary
sp=os.path.join(WORK_DIR,"result_ablation.txt")
sep="="*130
ORDER=["MixFLinear","MixFLinear_noPhase","MixFLinear_noFiLM","MixFLinear_singlePred","MixFLinear_shallowFreq","MixFLinear_freqOnly"]
DESC={"MixFLinear":"(core) Freq+FiLM-Time+Phase","MixFLinear_noPhase":"(core)-Phase","MixFLinear_noFiLM":"(core)-FiLM","MixFLinear_singlePred":"(core)-3Pred","MixFLinear_shallowFreq":"(core)-DeepFreq","MixFLinear_freqOnly":"(core)-Time"}
with open(sp,"w") as f:
    f.write(sep+chr(10))
    f.write("MixFLinear Ablation Study (P=48,336, 5 datasets)"+chr(10))
    f.write("Date: "+datetime.now().strftime("%Y-%m-%d %H:%M:%S")+chr(10))
    f.write("Input L="+str(S)+", lr="+str(LR)+", epochs="+str(EP)+chr(10))
    f.write(sep+chr(10)+chr(10))
    for ds,_ in DS:
        f.write(sep+chr(10)+"DATASET: "+ds+chr(10)+sep+chr(10)+chr(10))
        for mn,mi in [("MSE",0),("MAE",1)]:
            f.write("--- "+mn+" (BEST **) ---"+chr(10)+chr(10))
            hdr="{:<6}".format("Pred")
            for m in ORDER: hdr+="{:<20}".format(m.replace("MixFLinear","MF").replace("_no","-no").replace("_","-"))
            f.write(hdr+chr(10)); f.write("-"*(6+21*len(ORDER))+chr(10))
            for pl in PL:
                vals=[]
                for m in ORDER:
                    if m=="MixFLinear": v=CORE[ds][pl][mi]
                    elif (ds,pl) in all_res.get(m,{}): v=all_res[m][(ds,pl)][mi]
                    else: continue
                    vals.append((m,v))
                if not vals: continue
                best_val=min(v[1] for v in vals)
                row="{:<6} ".format(pl)
                for m in ORDER:
                    if m=="MixFLinear": v=CORE[ds][pl][mi]
                    elif (ds,pl) in all_res.get(m,{}): v=all_res[m][(ds,pl)][mi]
                    else: v=None
                    if v is not None:
                        row+=("**{:<18.6f}** ".format(v) if v==best_val else "{:<20.6f} ".format(v))
                f.write(row+chr(10))
            f.write(chr(10))
    # Summary ranking
    mse_w={m:0 for m in ORDER}; mae_w={m:0 for m in ORDER}; tr={m:0 for m in ORDER}
    for ds,_ in DS:
        for pl in PL:
            for mn,mi in [("MSE",0),("MAE",1)]:
                vals=[]
                for m in ORDER:
                    if m=="MixFLinear": v=CORE[ds][pl][mi]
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
                    for r,(m,_) in enumerate(ranked,1): tr[m]+=r
    f.write(sep+chr(10)+"RANKING (20 rows)"+chr(10)+sep+chr(10)+chr(10))
    f.write("{:<25} {:>10} {:>10} {:>10} {:>10}".format("Model","MSE Best","MAE Best","RankSum","Avg/row")+chr(10))
    f.write("-"*65+chr(10))
    for m in sorted(tr,key=tr.get):
        f.write("{:<25} {:>10} {:>10} {:>10} {:>10.2f}".format(m,mse_w[m],mae_w[m],tr[m],tr[m]/max(tr.values())*5 if max(tr.values())>0 else 0)+chr(10))
print("Saved: "+sp)
print("ABLATION_DONE")
