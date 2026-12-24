"""25 narrow tools, 52 new phrases. Usage: run_recommended_setup.py old|guide|guide+rules"""
import sys, json, re, time, statistics as st
from typing import Literal, Optional, Annotated
import cactus
V=sys.argv[1] if len(sys.argv)>1 else "guide+rules"; F=cactus.Field; OnOff=Literal["on","off"]
import first_setup as c0
def mk(rules):
    def T(*trig): return cactus.tool(triggers=list(trig)) if rules else cactus.tool
    D=lambda s: F(description=s)
    @T(r"\btimer\b")
    def set_timer(duration: Annotated[str,D("length of time, e.g. 10 minutes")]): "Start a countdown timer."
    @T(r"\balarm\b",r"\bwake me\b")
    def set_alarm(time: Annotated[str,D("clock time, e.g. 6:30 am")]): "Set an alarm to wake up at a clock time."
    @T(r"\bremind me\b")
    def create_reminder(task: Annotated[str,D("what to do, the words after 'to'")], when: Annotated[Optional[str],D("day or time")]=None): "Remind the user to do a task later."
    @T(r"\bcalendar\b",r"^schedule\b")
    def add_calendar_event(title: Annotated[str,D("name of the event")], when: Annotated[str,D("day and time")]): "Add a meeting, appointment or event to the calendar."
    @T(r"^(text|message)\b",r"\bsend (a |an )?(message|text)\b")
    def send_message(contact: Annotated[str,D("person to text")], body: Annotated[str,D("what to tell them")]): "Text a person a message, or let them know something."
    @T(r"^(call|phone|ring)\b")
    def call_contact(contact: Annotated[str,D("person to call")]): "Call, phone or ring a person."
    @T(r"^(open|launch)\b")
    def open_app(app: Annotated[str,D("name of the app")]): "Open or launch an app."
    @T(r"\b(turn up|raise|increase)\b.*\b(volume|sound)\b",r"\bvolume up\b",r"\blouder\b")
    def volume_up(): "Turn the volume up, make the sound louder."
    @T(r"\b(turn down|lower|reduce|decrease)\b.*\b(volume|sound)\b",r"\bvolume down\b",r"\bquieter\b")
    def volume_down(): "Turn the volume down, make the sound quieter."
    @T(r"^mute\b")
    def mute_sound(): "Mute the sound, silence the audio."
    @T(r"\bvolume (to|at)\b")
    def set_volume_level(level: Annotated[int,F(ge=0,le=100,description="volume number")]): "Set the volume to an exact number."
    @T(r"\b(turn up|raise|increase)\b.*\bbrightness\b",r"\bbrightness up\b",r"\bbrighter\b")
    def brightness_up(): "Make the screen brighter, increase the brightness."
    @T(r"\b(turn down|lower|reduce|decrease)\b.*\bbrightness\b",r"\bbrightness down\b",r"\bdimmer\b")
    def brightness_down(): "Make the screen dimmer, lower the brightness."
    @T(r"\bbrightness (to|at)\b")
    def set_brightness_level(level: Annotated[int,F(ge=0,le=100,description="brightness number")]): "Set the screen brightness to an exact number."
    @T(r"^play (?!the (previous|last|next))")
    def play_music(query: Annotated[Optional[str],D("song, artist or genre")]=None): "Play music, a song, an artist or a genre."
    @T(r"^pause\b",r"\bpause (the )?(music|song)\b")
    def pause_music(): "Pause or stop the music."
    @T(r"\bskip\b",r"\bnext (song|track)\b")
    def skip_song(): "Skip this song, play the next song or track."
    @T(r"\b(previous|last) (song|track)\b")
    def previous_song(): "Go back to the previous song or track."
    @T(r"\bweather\b",r"\bforecast\b")
    def get_weather(place: Annotated[Optional[str],D("city")]=None, day: Annotated[Optional[str],D("day")]=None): "Get the weather: rain, temperature, hot or cold."
    @T(r"\b(turn|switch)\b.*\bwi-?fi\b")
    def wifi(state: OnOff): "Turn wifi on or off."
    @T(r"\b(turn|switch)\b.*\bbluetooth\b")
    def bluetooth(state: OnOff): "Turn bluetooth on or off."
    @T(r"\b(turn|switch)\b.*\bdark mode\b")
    def dark_mode(state: OnOff): "Turn dark mode on or off."
    @T(r"\b(turn|switch)\b.*\bdo not disturb\b")
    def do_not_disturb(state: OnOff): "Turn do not disturb on or off, silence notifications."
    @T(r"\b(take|make) a note\b",r"^note\b")
    def create_note(text: Annotated[str,D("words to save")]): "Write down a note."
    @T(r"^lock\b")
    def lock_screen(): "Lock the screen or the computer."
    return [v for k,v in list(locals().items()) if callable(v) and k not in("T","D","rules")]
# both setups are turned into the same (intent, value) before marking
def norm(n,a):
    s=lambda k:str(a.get(k) or "").lower()
    if n=="set_timer": return "timer",s("minutes") or s("duration")
    if n=="set_alarm": return "alarm",s("time")
    if n=="create_reminder": return "remind",s("text") or s("task")
    if n=="add_calendar_event": return "event",s("title")
    if n in("send_message","call_contact"): return n[:4],s("contact")
    if n=="open_app": return "open",s("app")
    if n in("set_volume","set_brightness"):
        k=n[4:7]; return (k,s("level")) if a.get("level") is not None else (k,s("direction"))
    if n in("volume_up","volume_down","brightness_up","brightness_down"): return n[:3],n.split("_")[1]
    if n=="mute_sound": return "vol","mute"
    if n in("set_volume_level","set_brightness_level"): return n[4:7],s("level")
    if n=="control_music":
        x=a.get("action"); return "music",("play "+s("query")) if x=="play" else str(x)
    if n=="play_music": return "music","play "+s("query")
    if n in("pause_music","skip_song","previous_song"): return "music",{"pause_music":"pause","skip_song":"next","previous_song":"previous"}[n]
    if n=="get_weather": return "weather",s("place")
    if n=="toggle_setting": return s("setting"),"on" if a.get("on") else "off"
    if n in("wifi","bluetooth","dark_mode","do_not_disturb"): return n,s("state")
    if n=="create_note": return "note",s("text")
    if n=="lock_screen": return "lock",""
# fresh phrases: (group, phrase, intent, any of these must appear in the value)
N=[("plain",*x) for x in [
("set a timer for 45 minutes","timer","45"),("start a 3 minute timer","timer","3"),("set an alarm for 5:15 am","alarm","5:15"),("set an alarm for 9 pm","alarm","9","21"),
("remind me to call the bank on monday","remind","bank"),("remind me to take my medicine at 8 pm","remind","medicine"),("add team meeting tomorrow at 11 am to my calendar","event","meeting"),("schedule a haircut on saturday at 4 pm","event","haircut"),
("send a message to Arjun saying I reached home","send","arjun"),("text Meera happy birthday","send","meera"),("call Dr Sharma","call","sharma"),("open Google Chrome","open","chrome"),("open System Settings","open","settings"),
("turn up the volume","vol","up"),("set the volume to 25","vol","25"),("mute the sound","vol","mute"),("increase the brightness","bri","up"),("lower the brightness","bri","down"),
("play Arijit Singh","music","arijit"),("pause the music","music","pause"),("play the previous song","music","previous"),("next song","music","next"),("what's the weather tomorrow","weather",""),("weather in Bangalore","weather","bangalore","bengaluru"),
("turn on wifi","wifi","on"),("turn on bluetooth","bluetooth","on"),("turn off dark mode","dark_mode","off"),("turn on do not disturb","do_not_disturb","on"),("take a note: flight lands at 6","note","flight"),("lock the screen","lock","")]]
N+=[("indirect",*x) for x in [
("I can't sleep with all these pings","do_not_disturb","on"),("my eyes hurt, the screen is too bright","bri","down"),("I can't hear this video","vol","up"),("this song is boring","music","next"),("should I carry a jacket today","weather",""),("pasta needs 11 minutes","timer","11"),
("I have to be up by 5 tomorrow","alarm","5"),("Kabir should know I'm stuck in traffic","send","kabir"),("someone is walking up behind me, hide my screen","lock",""),("everything is so bright at night, go dark","dark_mode","on"),("it's too quiet","vol","up"),("I want to hear some rock","music","rock")]]
N+=[("nothing",q,None) for q in ["how tall is mount everest","book me a cab to the airport","my sister plays the guitar really well","don't open Safari","print this page","I think I left the stove on","what does ubiquitous mean","delete the last email","she told me to mute the TV yesterday","order groceries"]]
if __name__=="__main__":
    tools=c0.TOOLS if V=="old" else mk(V=="guide+rules")
    ag=cactus.Cactus(tools=tools); R={}; miss=[]; ms=[]; wrong=0
    for g,q,want,*vals in N:
        ag.reset(); t=time.perf_counter(); r=ag.complete(q); ms.append((time.perf_counter()-t)*1000)
        calls=[norm(c["name"],c.get("arguments") or {}) for c in r.get("function_calls") or []]
        ok=(not calls) if want is None else (len(calls)==1 and calls[0][0]==want and any((v==calls[0][1] if v in("on","off","up","down") else v in calls[0][1]) for v in vals))
        R.setdefault(g,[]).append(ok)
        if not ok: miss.append(f"  {g} | {q} -> {calls} {round(r.get('confidence') or 0,2)}"); wrong+=bool(calls)
    print(f"== {V}: {len(tools)} tools |",{g:f"{sum(v)}/{len(v)}" for g,v in R.items()},"| did a wrong thing:",wrong,"| ms median",round(st.median(ms)),"| peak MB",r.get("peak_ram_mb")); print("\n".join(miss))
