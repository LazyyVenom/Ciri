import json,sys; sys.path.insert(0,"..")
from first_setup import C
json.dump([c[1] for c in C],open("phrases.json","w"))
