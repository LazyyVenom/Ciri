# Same patterns plus a short veto list . Some test mistakes had been seen before the list was written, so trust the train figure more.
import gzip,json,re,sys,collections as C
exec(open("patterns_only.py").read().split("rows=[json")[0].replace("print(len(tools)","0 and print(len(tools)"))
CREATE={"set_alarm","create_reminder","add_calendar_event"}
undo=re.compile(r"\b(cancel|delete|remove|clear|clean|erase|empty|take off|get rid|turn off|stop|disable|change|move|reschedule|don'?t|do not|never)\b",re.I)
ask=re.compile(r"^(what|when|which|who|is|are|am|do|does|did|how|show|tell|check|list|read|confirm|give|any|have|can you (tell|show|check)|please (tell|show|check))\b|\bdo i have\b|\b(alarms|settings)\b",re.I)
media=re.compile(r"\b(radio|podcasts?|audio ?books?|book|game|station|f\.? ?m\.?|a\. ?m\.|episode|chapter|chess|scrabble)\b",re.I)
def run(split):
    acted=good=wrong=0; ins=0; left=C.Counter()
    rows=[json.loads(l) for l in gzip.open(f"data/en-{split}.json.gz","rt")]
    for r in rows:
        q=r["text"]; hit={n for n,ps in tools if any(p.search(q) for p in ps)}
        if undo.search(q) or ask.search(q): hit-=CREATE
        if media.search(q): hit-={"play_music","open_app"}
        ins+=r["label"] in OK
        if not hit: continue
        ok=r["label"] in OK and hit<=OK[r["label"]]
        good+=ok; wrong+=not ok
        if not ok: left[r["label"],sorted(hit)[0]]+=1
    print(split,len(rows),f"handled {good}/{ins}={100*good/ins:.0f}%",f"wrong {wrong}={100*wrong/len(rows):.1f}%",left.most_common(6))
for s in("train","test"): run(s)
