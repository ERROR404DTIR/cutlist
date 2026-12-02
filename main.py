#!/usr/bin/env python3
"""Plan one-dimensional cuts into fixed-length stock."""
import argparse,json

def plan(cuts,stock,kerf=0.0):
    if stock<=0 or kerf<0: raise ValueError("stock must be positive and kerf non-negative")
    values=[float(x) for x in cuts]
    if not values or any(x<=0 for x in values): raise ValueError("provide positive cut lengths")
    if any(x>stock for x in values): raise ValueError("a cut is longer than the stock length")
    boards=[]
    for cut in sorted(values,reverse=True):
        candidates=[]
        for i,b in enumerate(boards):
            extra=cut+(kerf if b else 0)
            if b["used"]+extra<=stock:
                candidates.append((stock-b["used"]-extra,i))
        if candidates:
            _,idx=min(candidates); b=boards[idx]
            b["used"]+=cut+(kerf if b["cuts"] else 0); b["cuts"].append(cut)
        else:
            boards.append({"cuts":[cut],"used":cut})
    for b in boards: b["waste"]=round(stock-b["used"],3); b["used"]=round(b["used"],3)
    return boards

def main():
    p=argparse.ArgumentParser(description="Pack cut lengths into stock boards using a kerf-aware heuristic.")
    p.add_argument("--stock",type=float,required=True); p.add_argument("--kerf",type=float,default=0)
    p.add_argument("--json",action="store_true"); p.add_argument("cuts",nargs="+",type=float)
    a=p.parse_args()
    try: result=plan(a.cuts,a.stock,a.kerf)
    except ValueError as e: p.error(str(e))
    if a.json: print(json.dumps(result,indent=2))
    else:
        for i,b in enumerate(result,1): print(f"Stock {i}: {' + '.join(map(str,b['cuts']))} | used {b['used']} | waste {b['waste']}")
        print(f"Boards: {len(result)} | total waste: {sum(x['waste'] for x in result):.3f}")
if __name__=="__main__": main()
