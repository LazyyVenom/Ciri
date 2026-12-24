"""Shows that Needle's answers change with the time of day. Same 56 phrases, fresh model for each pretend clock time.
Usage: run_clock_check.py [HH:MM ...]"""
import sys, datetime
import cactus, cactus.agent.grounding as grounding
from first_setup import *
times=sys.argv[1:] or ["16:02","16:02","17:53","08:00","23:30"]
real=datetime.datetime
class FakeModule: pass
def set_clock(hhmm):
    h,m=map(int,hhmm.split(":"))
    class Fixed(real):
        @classmethod
        def now(cls,tz=None): return real(2026,12,24,h,m,tzinfo=tz)
    fake=FakeModule(); fake.__dict__.update(datetime.__dict__); fake.datetime=Fixed; grounding.datetime=fake
first=None
for hhmm in times:
    set_clock(hhmm); ag=cactus.Cactus(tools=TOOLS); ag.complete("open Notes"); score={}; out={}
    for group,q,want,check in C:
        ag.reset(); c=ag.complete(q).get("function_calls") or []
        ok=(not c) if want is None else (len(c)==1 and c[0]["name"]==want and bool(check(c[0].get("arguments") or {})))
        score[group]=score.get(group,0)+ok; out[q]=[(x["name"],x.get("arguments")) for x in c]
    first=first or out; changed=[q for q in out if out[q]!=first[q]]
    print(hhmm,score,f"| {len(changed)} answers differ from {times[0]}:",changed,flush=True)
