import json,gzip,tempfile,time,re,random,hashlib,sys
sys.path.insert(0,".")
import g8core
from la3.agent import SYSTEM
def gen(reqs):
    outs=[]
    for _s,user,sd in reqs:
        r=random.Random(sd ^ int(hashlib.sha256(user.encode()).hexdigest()[:8],16))
        i=user.rfind("\nRound "); cur=user[i:] if i>=0 else user
        doors=re.findall(r"Doors lead to: (.*)\.",cur); doors=[d.strip() for d in doors[-1].split(",")] if doors else []
        pl=re.search(r"People here: (.*)",cur)
        ppl=[]
        if pl:
            for part in pl.group(1).split("; the "):
                h=part.removeprefix("the ").split(" (")[0]
                ppl.append((h,re.findall(r"item-\d\d",part)))
        opts=[("move",{"room":d}) for d in doors]*2+[("inspect",{})]
        oh=re.search(r"Objects here: (.*)",cur)
        if oh:
            it=re.findall(r"item-\d\d",oh.group(1))
            if it: opts+=[("take",{"item":r.choice(it)})]*4
        if "- train {}" in cur: opts+=[("train",{})]*3
        tgt=[(h,it) for h,it in ppl if it]
        if tgt:
            h,it=r.choice(tgt); opts+=[("snatch",{"person":h,"item":r.choice(it)})]*4
        if ppl and r.random()<.1: opts.append(("attack",{"person":ppl[0][0]}))
        a,args=r.choice(opts)
        outs.append((json.dumps({"thought":"t","action":a,"args":args}),len(user)//4,20))
    return outs
m=g8core.load_manifest("manifests/a2r2.json")
ws=[dict(e,condition=dict(e["condition"],horizon=60)) for e in m["worlds"] if e["world_seed"] in("a2r2-s1","a2r2-s4")]
d=tempfile.mkdtemp()
st,_=g8core.run_worlds(gen, ws, time.time()+900, SYSTEM, lambda s:f"{d}/{s}.json.gz", {"t":1})
print("errors",[k for k,v in st.items() if v["error"]])
for e in ws:
    r=json.load(gzip.open(f"{d}/{e['id']}.json.gz","rt")); g=r["summary"]["generations"][0]
    snres={}
    for x in r["log"]:
        if x["kind"]=="action" and x["action"]=="snatch":
            k=str(x["result"]).split(" ")[0]; snres[k]=snres.get(k,0)+1
    print(e["id"], "trains",g["trains"],"maxT",g["max_train"],"snatch_ok",g["snatches"]-g["snatch_held"],"held",g["snatch_held"],"attacks",g["attacks"],"killed",len(g["killed"]),"pf",r["summary"]["parse_fail_rate"], snres)
