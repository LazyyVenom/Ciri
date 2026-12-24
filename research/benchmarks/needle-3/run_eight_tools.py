"""First setup cut to 8 tools."""
from first_setup import *
KEEP=[set_timer,set_alarm,send_message,open_app,set_volume,control_music,get_weather,toggle_setting]
N={f.__name__ for f in KEEP}
ag=cactus.Cactus(tools=KEEP); R={}
for g,q,tool,chk in C:
    if tool and tool not in N: continue
    ag.reset(); r=ag.complete(q); c=r.get("function_calls") or []
    good=(not c) if tool is None else (len(c)==1 and c[0]["name"]==tool and bool(chk(c[0].get("arguments") or {})))
    R.setdefault(g,[]).append(good)
print("NEEDLE, 8 TOOLS:",{g:f"{sum(v)}/{len(v)}" for g,v in R.items()})
