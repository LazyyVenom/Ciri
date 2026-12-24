import sys; sys.path.insert(0,"..")
from first_setup import *
rows=[json.loads(l) for l in open("apple.jsonl")]; R={}; miss=[]
for (g,q,tool,chk),r in zip(C,rows):
    assert r["q"]==q
    a=json.loads(r["out"]) if r["out"].startswith("{") else {}
    name=a.get("tool"); good=(name in (None,"none")) if tool is None else (name==tool and bool(chk(a)))
    R.setdefault(g,[]).append(good)
    if not good: miss.append((g,q,r["out"][:140]))
print("APPLE ON-DEVICE, 14 TOOLS:",{g:f"{sum(v)}/{len(v)}" for g,v in R.items()})
ms=[r["ms"] for r in rows]; print("latency ms median",round(st.median(ms)),"max",round(max(ms)))
for m in miss: print("MISS",*m,sep=" | ")
