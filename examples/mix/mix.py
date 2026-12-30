"""Reweight an AI comparison from per-category counts. Python 3.10+ standard library."""
import argparse
import csv
from fractions import Fraction as F
import json
from pathlib import Path


def validate(rows):
    if not rows or len({r[0] for r in rows}) != len(rows):
        raise ValueError("Supply unique categories.")
    for name,n,a,b,w in rows:
        if not name or name.strip()!=name or not name.isprintable():
            raise ValueError("Supply a label for each category.")
        if any(type(x) is not int or x<0 for x in (n,a,b,w)) or not n or max(a,b)>n:
            raise ValueError("Check positive sample sizes and correct counts.")
    if not sum(x[4] for x in rows):
        raise ValueError("At least one target weight must be positive.")


def read(source):
    with Path(source).open(encoding="utf-8-sig",newline="") as f:
        reader = csv.reader(f,strict=True)
        if next(reader,None)!=["category","tested","old_correct","new_correct","target_weight"]:
            raise ValueError("Use the header in weights.csv.")
        rows = []
        for i,rec in enumerate(reader,2):
            if len(rec)!=5 or not all(v.isascii() and v.isdigit() for v in rec[1:]):
                raise ValueError(f"Check the four integer fields at record {i}.")
            rows.append((rec[0],*(int(v) for v in rec[1:])))
    validate(rows)
    return rows


def estimate(rows):
    """Fixed conditional scores. The last field is the target mass for the category."""
    validate(rows)
    size=sum(w for _,_,_,_,w in rows)
    old=sum(F(w*a,n) for _,n,a,_,w in rows)
    new=sum(F(w*b,n) for _,n,_,b,w in rows)
    gap=new-old
    return dict(total_weight=size, old_score=str(old), new_score=str(new), margin=str(gap),
                old_percent=float(100*old/size), new_percent=float(100*new/size),
                change_points=float(100*gap/size),
                higher="tie" if not gap else ("new" if gap>0 else "old"))


def within(rows, radius, maximize=True):
    """Max/min new minus old when each test count may change by radius, total fixed."""
    validate(rows)
    if type(radius) is not int or radius<0:
        raise ValueError("The radius must be a nonnegative integer.")
    weights=[max(0,n-radius) for _,n,*_ in rows]
    remain=sum(r[1] for r in rows)-sum(weights)
    order=sorted(range(len(rows)), key=lambda i:F(rows[i][3]-rows[i][2],rows[i][1]),
                 reverse=maximize)
    for i in order:
        add=min(remain,rows[i][1]+radius-weights[i])
        weights[i]+=add
        remain-=add
    if remain:
        raise ArithmeticError("Unassigned weight.")
    return [(*r[:4],w) for r,w in zip(rows,weights)]


if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("table",type=Path)
    cli.add_argument("--radius",type=int,help="Allowed change in each original category weight")
    args=cli.parse_args()
    try:
        cases=read(args.table)
        output=dict(observed=estimate([(*r[:4],r[1]) for r in cases]),weighted=estimate(cases))
        if args.radius is not None:
            output["min_margin"]=estimate(within(cases,args.radius,False))
            output["max_margin"]=estimate(within(cases,args.radius,True))
        print(json.dumps(output,indent=2))
    except (ValueError,csv.Error,OSError) as exc:
        cli.error(str(exc))
