# How our Needle trigger patterns behave on commands written by other people (MASSIVE, English test set). Patterns only, no model.
import re,gzip,json,sys,collections as C
src=open("../needle-3/run_recommended_setup.py").read(); data="data/en-test.json.gz"
body=src[src.index("def mk(rules)"):src.index("# both setups")]
tools=[]
for m in re.finditer(r"@T\((.*?)\)\n\s+def (\w+)\(",body,re.S):
    pats=re.findall(r'r"((?:[^"\\]|\\.)*)"',m.group(1)); tools.append((m.group(2),[re.compile(p,re.I) for p in pats]))
print(len(tools),"tools with patterns")
OK={"alarm_set":{"set_alarm"},"calendar_set":{"create_reminder","add_calendar_event"},"audio_volume_up":{"volume_up"},"audio_volume_down":{"volume_down"},"audio_volume_mute":{"mute_sound"},"audio_volume_other":{"set_volume_level","volume_up","volume_down"},"play_music":{"play_music"},"weather_query":{"get_weather"}}
rows=[json.loads(l) for l in gzip.open(data,"rt")]
R=C.defaultdict(C.Counter); fp=C.Counter(); ex=C.defaultdict(list)
for r in rows:
    q,l=r["text"],r["label"]; hit=[n for n,ps in tools if any(p.search(q) for p in ps)]
    if l in OK:
        k="none" if not hit else "right" if set(hit)<=OK[l] else "mixed" if set(hit)&OK[l] else "wrong"
        R[l][k]+=1
    else:
        k="none" if not hit else "fires"; R["(no tool: other intents)"][k]+=1
        if hit: fp[(l,hit[0])]+=1; ex[(l,hit[0])].append(q)
for l,c in R.items(): print(l,sum(c.values()),dict(c))
inn=[c for l,c in R.items() if l in OK]; print("in-scope total",sum(sum(c.values()) for c in inn),"right",sum(c["right"] for c in inn),"none",sum(c["none"] for c in inn),"wrong/mixed",sum(c["wrong"]+c["mixed"] for c in inn))
for k,v in fp.most_common(14): print(v,k,ex[k][:3])
