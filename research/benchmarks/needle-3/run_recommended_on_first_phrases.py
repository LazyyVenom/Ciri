"""Recommended setup on the plain and casual phrases from the first test."""
import cactus, run_recommended_setup as rerun
from first_setup import C
W={"set a timer for 10":("timer","10"),"wake me up":("alarm","6:30"),"remind me to pay":("remind","rent"),"add dentist":("event","dentist"),"text mom":("send","mom"),"call Rahul":("call","rahul"),"open Safari":("open","safari"),"turn the volume down":("vol","down"),"set brightness":("bri","40"),"play some jazz":("music","jazz"),"skip this":("music","next"),"what's the weather":("weather","delhi"),"turn off blue":("bluetooth","off"),"turn on dark":("dark_mode","on"),"make a note":("note","mango42"),"lock my mac":("lock",""),
"timer half":("timer","half"),"give me an hour":("timer","hour and a half"),"yo mute":("vol","mute"),"uh can you":("music","pause"),"get me up":("alarm","quarter to seven","6:45"),"let Priya":("send","priya"),"ring my dad":("call","dad"),"fire up":("open","spotify"),"kill the wifi":("wifi","off"),"crank":("vol","up"),"jot down":("note","charger"),"don't let me":("remind","laundry"),"put lunch":("event","lunch"),"next track":("music","next"),"is it hot":("weather","mumbai"),"lock it":("lock","")}
for rules in (False,True):
    ag=cactus.Cactus(tools=rerun.mk(rules)); R={}; miss=[]
    for g,q,_,_ in C:
        if g not in("plain","casual"): continue
        want,*vals=next(v for k,v in W.items() if q.startswith(k))
        ag.reset(); r=ag.complete(q); c=[rerun.norm(x["name"],x.get("arguments") or {}) for x in r.get("function_calls") or []]
        ok=len(c)==1 and c[0][0]==want and any(v in c[0][1] for v in vals)
        R.setdefault(g,[]).append(ok)
        if not ok: miss.append(f"  {g} | {q} -> {c}")
    print("FIRST-TEST PHRASES","guide+rules" if rules else "guide",{g:f"{sum(v)}/{len(v)}" for g,v in R.items()}); print("\n".join(miss))
