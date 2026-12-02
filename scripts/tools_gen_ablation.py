import re, os

# ====== DATA: Combine old + new ablation ======

# OLD: 5 datasets from result_ablation.txt
OLD_CORE = {
    "ETTh1": {48:(0.346883,0.381022), 336:(0.448540,0.446930)},
    "Electricity": {48:(0.107627,0.201723), 336:(0.163741,0.256305)},
    "Traffic": {48:(0.333959,0.235002), 336:(0.398875,0.267269)},
    "Weather": {48:(0.116344,0.160192), 336:(0.243051,0.280716)},
    "Exchange": {48:(0.049373,0.155613), 336:(0.375868,0.443177)},
}
OLD_ABL = {
    "MixFLinear_noPhase":     {"ETTh1":{48:(0.355854,0.385502),336:(0.452516,0.448634)},"Electricity":{48:(0.107617,0.201826),336:(0.164796,0.256937)},"Traffic":{48:(0.335294,0.236789),336:(0.398556,0.268708)},"Weather":{48:(0.114845,0.157707),336:(0.244914,0.282814)},"Exchange":{48:(0.046517,0.152221),336:(0.445484,0.496667)}},
    "MixFLinear_noFiLM":      {"ETTh1":{48:(0.341707,0.380602),336:(0.450170,0.443330)},"Electricity":{48:(0.108155,0.202016),336:(0.164147,0.255880)},"Traffic":{48:(0.335770,0.236821),336:(0.400490,0.268784)},"Weather":{48:(0.115632,0.159684),336:(0.242313,0.280718)},"Exchange":{48:(0.048125,0.153820),336:(0.386746,0.451918)}},
    "MixFLinear_singlePred":  {"ETTh1":{48:(0.350116,0.384448),336:(0.457749,0.454730)},"Electricity":{48:(0.107843,0.201847),336:(0.164047,0.256405)},"Traffic":{48:(0.333853,0.235407),336:(0.399033,0.267782)},"Weather":{48:(0.116507,0.157551),336:(0.246411,0.282491)},"Exchange":{48:(0.050381,0.158639),336:(0.407396,0.461966)}},
    "MixFLinear_shallowFreq": {"ETTh1":{48:(0.360110,0.392897),336:(0.512294,0.492576)},"Electricity":{48:(0.111210,0.206413),336:(0.173310,0.270185)},"Traffic":{48:(0.361755,0.265047),336:(0.422742,0.298993)},"Weather":{48:(0.120709,0.169114),336:(0.246450,0.284529)},"Exchange":{48:(0.047910,0.153251),336:(0.337404,0.420707)}},
    "MixFLinear_freqOnly":    {"ETTh1":{48:(0.343939,0.381293),336:(0.455557,0.452876)},"Electricity":{48:(0.108202,0.202485),336:(0.163970,0.256203)},"Traffic":{48:(0.338310,0.237859),336:(0.401743,0.270618)},"Weather":{48:(0.116344,0.158910),336:(0.245538,0.278142)},"Exchange":{48:(0.047571,0.153237),336:(0.389761,0.455082)}},
}

# NEW: 6 datasets from log_ablation_new.txt
NEW_CORE = {
    "PEMS03":   {48:(0.0930,0.1929),   336:(0.1642,0.2493)},
    "Solar":    {48:(0.1504,0.1926),   336:(0.1996,0.2497)},
    "PEMS-BAY": {48:(0.4576,0.3112),   336:(0.6160,0.3911)},
    "ETTh2":    {48:(0.2281,0.3034),   336:(0.3870,0.4183)},
    "ETTm1":    {48:(0.2573,0.3162),   336:(0.3764,0.3964)},
    "ETTm2":    {48:(0.1293,0.2255),   336:(0.2787,0.3278)},
}
NEW_ABL = {
    "MixFLinear_noPhase":     {"PEMS03":{48:(0.092426,0.192481),336:(0.163868,0.248955)},"Solar":{48:(0.148003,0.190022),336:(0.198026,0.248370)},"PEMS-BAY":{48:(0.459793,0.311634),336:(0.616035,0.389668)},"ETTh2":{48:(0.230570,0.306971),336:(0.425626,0.434132)},"ETTm1":{48:(0.261675,0.319966),336:(0.368082,0.394226)},"ETTm2":{48:(0.139530,0.233646),336:(0.286145,0.333384)}},
    "MixFLinear_noFiLM":      {"PEMS03":{48:(0.094097,0.193955),336:(0.164783,0.250749)},"Solar":{48:(0.150076,0.191247),336:(0.199516,0.248427)},"PEMS-BAY":{48:(0.455081,0.311908),336:(0.626844,0.390362)},"ETTh2":{48:(0.231865,0.310628),336:(0.412768,0.422811)},"ETTm1":{48:(0.260994,0.319655),336:(0.378758,0.398326)},"ETTm2":{48:(0.127686,0.220881),336:(0.280430,0.328462)}},
    "MixFLinear_singlePred":  {"PEMS03":{48:(0.092425,0.192763),336:(0.164508,0.249813)},"Solar":{48:(0.147624,0.189627),336:(0.202217,0.251978)},"PEMS-BAY":{48:(0.460013,0.312972),336:(0.617803,0.389953)},"ETTh2":{48:(0.232301,0.309407),336:(0.393761,0.421262)},"ETTm1":{48:(0.265229,0.320323),336:(0.380020,0.403064)},"ETTm2":{48:(0.127958,0.225844),336:(0.282953,0.330112)}},
    "MixFLinear_shallowFreq": {"PEMS03":{48:(0.094975,0.195619),336:(0.164667,0.251280)},"Solar":{48:(0.155066,0.209998),336:(0.205764,0.253995)},"PEMS-BAY":{48:(0.472668,0.316359),336:(0.666638,0.406521)},"ETTh2":{48:(0.238589,0.318038),336:(0.416429,0.433447)},"ETTm1":{48:(0.261446,0.323035),336:(0.375902,0.400642)},"ETTm2":{48:(0.134342,0.228131),336:(0.288877,0.336507)}},
    "MixFLinear_freqOnly":    {"PEMS03":{48:(0.092894,0.193684),336:(0.163242,0.250477)},"Solar":{48:(0.143856,0.196403),336:(0.200257,0.249235)},"PEMS-BAY":{48:(0.454769,0.311114),336:(0.628117,0.390125)},"ETTh2":{48:(0.235059,0.308179),336:(0.381163,0.409486)},"ETTm1":{48:(0.262532,0.320768),336:(0.375516,0.394206)},"ETTm2":{48:(0.130560,0.222471),336:(0.282660,0.328969)}},
}

# Merge
ALL_CORE = {**OLD_CORE, **NEW_CORE}
ALL_ABL = {}
for abl_name in OLD_ABL:
    ALL_ABL[abl_name] = {**OLD_ABL[abl_name], **NEW_ABL[abl_name]}

ALL_DS = ["ETTh1","Electricity","Traffic","Weather","Exchange","PEMS03","Solar","PEMS-BAY","ETTh2","ETTm1","ETTm2"]
ORDER = ["MixFLinear","MixFLinear_noPhase","MixFLinear_noFiLM","MixFLinear_singlePred","MixFLinear_shallowFreq","MixFLinear_freqOnly"]
SHORT = {"MixFLinear":"MF","MixFLinear_noPhase":"MF-noPhase","MixFLinear_noFiLM":"MF-noFiLM","MixFLinear_singlePred":"MF-singlePred","MixFLinear_shallowFreq":"MF-shallowFreq","MixFLinear_freqOnly":"MF-freqOnly"}

PL = [48,336]

out = []
sep = "="*150
out.append(sep)
out.append("MixFLinear FULL Ablation Study (P=48,336, 11 datasets)")
out.append("L=336, lr=0.001, epochs=15")
out.append(sep+"\n")

for ds in ALL_DS:
    out.append(sep)
    out.append("DATASET: "+ds)
    out.append(sep+"\n")
    for mn,mi in [("MSE",0),("MAE",1)]:
        out.append("--- "+mn+" (BEST **) ---\n")
        hdr = "{:<8}".format("Pred")
        for m in ORDER:
            hdr += "{:<18s}".format(SHORT[m])
        out.append(hdr)
        out.append("-"*(8+18*len(ORDER)))
        for pl in PL:
            vals = []
            for m in ORDER:
                if m == "MixFLinear":
                    if ds in ALL_CORE and pl in ALL_CORE[ds]:
                        vals.append((m, ALL_CORE[ds][pl][mi]))
                elif m in ALL_ABL and ds in ALL_ABL[m] and pl in ALL_ABL[m][ds]:
                    vals.append((m, ALL_ABL[m][ds][pl][mi]))
            if not vals: continue
            best = min(v[1] for v in vals)
            row = "{:<8}".format(pl)
            for m in ORDER:
                v = None
                if m == "MixFLinear":
                    if ds in ALL_CORE and pl in ALL_CORE[ds]: v = ALL_CORE[ds][pl][mi]
                elif m in ALL_ABL and ds in ALL_ABL[m] and pl in ALL_ABL[m][ds]:
                    v = ALL_ABL[m][ds][pl][mi]
                if v is not None:
                    row += ("**{:<16.6f}**".format(v) if abs(v-best)<1e-10 else "{:<18.6f}".format(v))
            out.append(row)
        out.append("")

# Combined ranking
out.append(sep)
out.append("COMBINED RANKING (44 rows = 11 datasets x 2 pred_len x 2 metrics)")
out.append(sep+"\n")
mse_w = {m:0 for m in ORDER}
mae_w = {m:0 for m in ORDER}
rank_sum = {m:0 for m in ORDER}
for ds in ALL_DS:
    for pl in PL:
        for mn,mi in [("MSE",0),("MAE",1)]:
            vals = []
            for m in ORDER:
                if m == "MixFLinear":
                    if ds in ALL_CORE and pl in ALL_CORE[ds]: vals.append((m, ALL_CORE[ds][pl][mi]))
                elif m in ALL_ABL and ds in ALL_ABL[m] and pl in ALL_ABL[m][ds]:
                    vals.append((m, ALL_ABL[m][ds][pl][mi]))
            if vals:
                bv = min(v[1] for v in vals)
                for m,v in vals:
                    if abs(v-bv) < 1e-10:
                        if mn == "MSE": mse_w[m] += 1
                        else: mae_w[m] += 1
                ranked = sorted(vals, key=lambda x: x[1])
                for r,(m,_) in enumerate(ranked,1): rank_sum[m] += r

out.append("{:<28s} {:>10s} {:>10s} {:>10s} {:>10s}".format("Model","MSE Best","MAE Best","RankSum","Avg/row"))
out.append("-"*70)
for m in sorted(rank_sum, key=rank_sum.get):
    total = len(ALL_DS)*4
    out.append("{:<28s} {:>10d} {:>10d} {:>10d} {:>10.2f}".format(m, mse_w[m], mae_w[m], rank_sum[m], rank_sum[m]/max(rank_sum.values())*total if max(rank_sum.values())>0 else 0))

result = "\n".join(out)
print(result)
# Write to file
with open("/tmp/abl_complete.txt","w") as f:
    f.write(result)
print("\nSaved to /tmp/abl_complete.txt")
