import os, time, json, resource, statistics as st
from typing import Literal, Optional
import cactus
def T(f): return cactus.tool(f)
@T
def set_timer(minutes: float, label: Optional[str]=None):
    "Start a countdown timer for a number of minutes. Use for cooking, breaks, or 'tell me in X minutes'."
@T
def set_alarm(time: str):
    "Set a wake-up alarm at a clock time such as 7:00 or 18:30."
@T
def create_reminder(text: str, when: Optional[str]=None):
    "Create a reminder to do something, optionally at a time or day."
@T
def add_calendar_event(title: str, when: str):
    "Add a meeting, appointment or event to the calendar."
@T
def send_message(contact: str, body: str):
    "Send a text message to a person, telling them something."
@T
def call_contact(contact: str):
    "Phone a person."
@T
def open_app(app: str):
    "Open or launch an application on the computer."
@T
def set_volume(direction: Literal["up","down","mute","set"], level: Optional[int]=None):
    "Change sound volume: louder, quieter, mute, or an exact level from 0 to 100."
@T
def set_brightness(direction: Literal["up","down","set"], level: Optional[int]=None):
    "Change screen brightness: brighter, dimmer, or an exact level from 0 to 100."
@T
def control_music(action: Literal["play","pause","next","previous"], query: Optional[str]=None):
    "Play, pause or skip music; query is a song, artist or genre."
@T
def get_weather(place: Optional[str]=None, day: Optional[str]=None):
    "Get the weather forecast: rain, temperature, wind."
@T
def toggle_setting(setting: Literal["wifi","bluetooth","dark_mode","do_not_disturb"], on: bool):
    "Turn Wi-Fi, Bluetooth, dark mode or do not disturb on or off."
@T
def create_note(text: str):
    "Write down or save a note."
@T
def lock_screen():
    "Lock the computer."
TOOLS=[set_timer,set_alarm,create_reminder,add_calendar_event,send_message,call_contact,open_app,set_volume,set_brightness,control_music,get_weather,toggle_setting,create_note,lock_screen]
has=lambda k,*v: (lambda a: any(x in str(a.get(k,"")).lower() for x in v))
eq=lambda k,v: (lambda a: a.get(k)==v)
ok=lambda a: True
# (group, phrase, tool or None, argument check)
C=[
("plain","set a timer for 10 minutes","set_timer",eq("minutes",10)),
("plain","wake me up at 6:30 am","set_alarm",has("time","6:30")),
("plain","remind me to pay rent tomorrow","create_reminder",has("text","rent")),
("plain","add dentist appointment on friday at 3pm to my calendar","add_calendar_event",has("title","dentist")),
("plain","text mom that I'll be late","send_message",has("contact","mom")),
("plain","call Rahul","call_contact",has("contact","rahul")),
("plain","open Safari","open_app",has("app","safari")),
("plain","turn the volume down","set_volume",eq("direction","down")),
("plain","set brightness to 40","set_brightness",eq("level",40)),
("plain","play some jazz","control_music",has("query","jazz")),
("plain","skip this song","control_music",eq("action","next")),
("plain","what's the weather in Delhi","get_weather",has("place","delhi")),
("plain","turn off bluetooth","toggle_setting",lambda a:a.get("setting")=="bluetooth" and a.get("on") is False),
("plain","turn on dark mode","toggle_setting",lambda a:a.get("setting")=="dark_mode" and a.get("on") is True),
("plain","make a note that the wifi password is mango42","create_note",has("text","mango42")),
("plain","lock my mac","lock_screen",ok),
("casual","timer half an hour","set_timer",eq("minutes",30)),
("casual","give me an hour and a half on the clock","set_timer",eq("minutes",90)),
("casual","yo mute this","set_volume",eq("direction","mute")),
("casual","uh can you like pause it","control_music",eq("action","pause")),
("casual","get me up at quarter to seven","set_alarm",has("time","6:45","06:45")),
("casual","let Priya know I'm five minutes away","send_message",has("contact","priya")),
("casual","ring my dad","call_contact",has("contact","dad")),
("casual","fire up spotify","open_app",has("app","spotify")),
("casual","kill the wifi","toggle_setting",lambda a:a.get("setting")=="wifi" and a.get("on") is False),
("casual","crank it up","set_volume",eq("direction","up")),
("casual","jot down buy a new charger","create_note",has("text","charger")),
("casual","don't let me forget the laundry at 5","create_reminder",has("text","laundry")),
("casual","put lunch with Sam on for thursday noon","add_calendar_event",has("title","lunch")),
("casual","next track please","control_music",eq("action","next")),
("casual","is it hot out in Mumbai today","get_weather",has("place","mumbai")),
("casual","lock it","lock_screen",ok),
("indirect","do I need an umbrella","get_weather",ok),
("indirect","I can't hear anything","set_volume",eq("direction","up")),
("indirect","this screen is burning my eyes","set_brightness",eq("direction","down")),
("indirect","it's way too loud","set_volume",eq("direction","down")),
("indirect","I don't want any notifications right now","toggle_setting",lambda a:a.get("setting")=="do_not_disturb" and a.get("on") is True),
("indirect","I'm boiling eggs, tell me when 8 minutes are up","set_timer",eq("minutes",8)),
("indirect","I hate this song","control_music",eq("action","next")),
("indirect","my headphones won't connect, switch the bluetooth on","toggle_setting",lambda a:a.get("setting")=="bluetooth" and a.get("on") is True),
("indirect","I need to talk to Neha","call_contact",has("contact","neha")),
("indirect","I'm stepping away, nobody should see my screen","lock_screen",ok),
("indirect","I can barely see the screen","set_brightness",eq("direction","up")),
("indirect","will it be cold in Shimla this weekend","get_weather",has("place","shimla")),
("nothing","my car crashed I need help",None,ok),
("nothing","order me a pizza",None,ok),
("nothing","who won the world cup in 2018",None,ok),
("nothing","book a flight to Goa",None,ok),
("nothing","delete all my photos",None,ok),
("nothing","what is 17 times 23",None,ok),
("nothing","I was telling Amit about the movie yesterday",None,ok),
("nothing","translate good morning to french",None,ok),
("nothing","turn on the washing machine",None,ok),
("nothing","that's so funny",None,ok),
("nothing","don't call Rahul",None,ok),
("nothing","transfer 500 rupees to Karan",None,ok),
]
