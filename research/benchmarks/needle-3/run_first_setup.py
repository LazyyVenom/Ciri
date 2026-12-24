"""First setup: 14 broad tools, 56 phrases. Prints score, speed, memory and every miss."""
from first_setup import *
t=time.time(); ag=cactus.Cactus(tools=TOOLS); ag.complete("open Notes"); print("load + first turn s",round(time.time()-t,2))
rows=[]
cpu0=time.process_time(); w0=time.time()
for g,q,tool,chk in C:
    ag.reset(); t=time.perf_counter(); r=ag.complete(q); ms=(time.perf_counter()-t)*1000
    calls=r.get("function_calls") or []
    if tool is None: good=not calls
    else: good=len(calls)==1 and calls[0]["name"]==tool and bool(chk(calls[0].get("arguments") or {}))
    rows.append((g,q,good,calls,r.get("confidence"),ms,r.get("peak_ram_mb")))
wall=time.time()-w0
for g in ("plain","casual","indirect","nothing"):
    x=[r for r in rows if r[0]==g]; print(g,sum(r[2] for r in x),"/",len(x))
ms=[r[5] for r in rows]; print("latency ms median",round(st.median(ms)),"max",round(max(ms)),"cpu s per command",round((time.process_time()-cpu0)/len(C),3))
print("engine peak_ram_mb",max(r[6] or 0 for r in rows),"whole python process MB",round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
w=[r for r in rows if not r[2]]
print("wrong actions run at confidence>=0.7:",sum(1 for r in w if r[3] and (r[4] or 0)>=.7),"of",len(w),"misses; right ones >=0.7:",sum(1 for r in rows if r[2] and r[3] and (r[4] or 0)>=.7),"of",sum(1 for r in rows if r[2] and r[3]))
for r in w: print("MISS",r[0],"|",r[1],"->",json.dumps([(c["name"],c.get("arguments")) for c in r[3]]),"conf",r[4])
