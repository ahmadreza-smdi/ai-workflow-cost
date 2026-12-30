"""Rebuild every scenario and check the held-out totals from the paired study."""
import csv
import json
from fractions import Fraction as F
from pathlib import Path
import sys
from mix import read,estimate,within

HERE=Path(__file__).resolve().parent


def write_csv(p,fields,rows):
    with p.open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(fields)
        w.writerows(rows)


def run(out):
    rows=read(HERE/"weights.csv")
    if len(rows)!=77 or any(r[1]!=40 for r in rows) or sum(r[4] for r in rows)!=10003:
        raise ValueError("Expected the BANKING77 comparison.")
    diffs=[F(b-a,n) for _,n,a,b,_ in rows]
    full=[(*r[:4],r[1])for r in rows]
    base=F(estimate(full)["margin"])
    spread=max(diffs)-min(diffs)
    threshold=-base/spread
    assert (base,spread,threshold)==(-15,F(1,4),60)
    pos=[i for i,d in enumerate(diffs)if d==max(diffs)]
    neg=[i for i,d in enumerate(diffs)if d==min(diffs)]
    assert len(pos)==len(neg)==2
    plans={"test":full,"training_mix":rows}
    for moved in [40,60,61,64]:
        w=[r[1] for r in rows]
        for j in range(moved):
            w[pos[j%2]]+=1
            w[neg[j%2]]-=1
        scenario=[(*r[:4],v)for r,v in zip(rows,w)]
        assert F(estimate(scenario)["margin"])==base+moved*spread
        plans["shift_"+str(moved)]=scenario
    for radius in [4,5]:
        for maximize in [False,True]:
            plans["radius_"+str(radius)+("_max" if maximize else "_min")]=within(rows,radius,maximize)
    out.mkdir(exist_ok=True,parents=True)
    records={k:estimate(v)for k,v in plans.items()}
    for key,v in plans.items():
        s=records[key]["total_weight"]
        moved=sum(abs(F(w,s)-F(n,3080)) for _,n,a,b,w in v)/2
        records[key]["share_moved_percent"]=float(moved*100)
        if s==3080:
            assert F(records[key]["margin"])<=base+spread*moved*s
    (out/"results.json").write_text(json.dumps(records,indent=2)+"\n",encoding="utf-8")
    fields=["category","old_correct","new_correct",*plans.keys()]
    write_csv(out/"scenarios.csv",fields,([r[0],r[2],r[3]]+[v[i][4]for v in plans.values()]
                                         for i,r in enumerate(rows)))
    return records


if __name__=="__main__":
    for key,d in run(Path(sys.argv[1])).items():
        print(key,d["margin"],d["higher"])
