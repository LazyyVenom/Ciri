# Word-count classifier, no neural network. Trained on MASSIVE train, threshold picked on validation, scored on test. Usage: word_classifier.py en|hi
import gzip,json,sys,math,random,time,collections as C
lang=sys.argv[1] if len(sys.argv)>1 else "en"; random.seed(0)
IN={"alarm_set":"set_alarm","calendar_set":"remind_or_event","audio_volume_up":"vol_up","audio_volume_down":"vol_down","audio_volume_mute":"mute","audio_volume_other":"vol_set","play_music":"play_music","weather_query":"weather"}
def load(s):
    o=[]
    for l in gzip.open(f"data/{lang}-{s}.json.gz","rt"):
        r=json.loads(l); w=["<s>"]+r["text"].lower().split()+["</s>"]
        f=set(w[1:-1])|{a+" "+b for a,b in zip(w,w[1:])}; o.append((sorted(f),r["label"],r["text"]))
    return o
tr,va,te=load("train"),load("validation"),load("test")
labs=sorted({l for _,l,_ in tr}); K=len(labs); ix={l:i for i,l in enumerate(labs)}
df=C.Counter(f for x,_,_ in tr for f in x); N=len(tr)
W={}; b=[0.0]*K
def vec(x):
    v=[(f,math.log(N/df[f])+1) for f in x if f in df]; n=math.sqrt(sum(a*a for _,a in v)) or 1; return [(f,a/n) for f,a in v]
def prob(v):
    s=b[:]
    for f,a in v:
        w=W.get(f)
        if w:
            for k in range(K): s[k]+=a*w[k]
    m=max(s); e=[math.exp(z-m) for z in s]; t=sum(e); return [z/t for z in e]
T=[(vec(x),ix[l]) for x,l,_ in tr]; t0=time.time()
for ep in range(6):
    random.shuffle(T); lr=2.0/(1+ep)
    for v,y in T:
        p=prob(v)
        for k in range(K):
            g=(k==y)-p[k]
            if abs(g)<1e-3: continue
            b[k]+=lr*.1*g
            for f,a in v: W.setdefault(f,[0.0]*K)[k]+=lr*g*a
print(lang,"trained s",round(time.time()-t0)); 
def run(D):
    o=[]
    for x,l,q in D:
        p=prob(vec(x)); c=C.Counter()
        for k,z in enumerate(p): c[IN.get(labs[k],"nothing")]+=z
        a,cf=c.most_common(1)[0]; o.append((IN.get(l,"nothing"),a,cf,q,labs[max(range(K),key=p.__getitem__)]==l))
    return o
V,E=run(va),run(te); print("60-way accuracy test",round(100*sum(e[4] for e in E)/len(E),1))
def score(O,t):
    act=[o for o in O if o[1]!="nothing" and o[2]>=t]; ins=[o for o in O if o[0]!="nothing"]
    good=sum(o[0]==o[1] for o in act); bad=len(act)-good
    return dict(t=t,handled=f"{good}/{len(ins)}={100*good/len(ins):.0f}%",wrong_actions=f"{bad}/{len(O)}={100*bad/len(O):.2f}%",wrong_of_acted=f"{100*bad/max(1,len(act)):.1f}%")
for t in(0,.5,.7,.8,.9,.95): print(score(E,t))
best=next(t/100 for t in range(0,100) if (lambda s:float(s["wrong_of_acted"][:-1])<=2.0)(score(V,t/100)))
print("threshold picked on validation for <=2% wrong of acted:",best,"-> test",score(E,best))
print("still wrong at that threshold:",[(o[3],o[0],o[1],round(o[2],2)) for o in E if o[1]!="nothing" and o[2]>=best and o[0]!=o[1]][:12])
print("--- hand-written phrases, same model, threshold 0.9 and 0.5")
H=[("do I need an umbrella","weather"),("I can't hear anything","vol_up"),("it's way too loud","vol_down"),("will it be cold in Shimla this weekend","weather"),("I can't hear this video","vol_up"),("should I carry a jacket today","weather"),("I have to be up by 5 tomorrow","set_alarm"),("it's too quiet","vol_up"),("I want to hear some rock","play_music")]
Z=["how tall is mount everest","book me a cab to the airport","my sister plays the guitar really well","don't open Safari","print this page","I think I left the stove on","what does ubiquitous mean","delete the last email","she told me to mute the TV yesterday","order groceries","my car crashed I need help","order me a pizza","who won the world cup in 2018","book a flight to Goa","delete all my photos","what is 17 times 23","I was telling Amit about the movie yesterday","translate good morning to french","turn on the washing machine","that's so funny","don't call Rahul","transfer 500 rupees to Karan"]
def one(q):
    w=["<s>"]+q.lower().split()+["</s>"]; f=set(w[1:-1])|{a+" "+b for a,b in zip(w,w[1:])}
    t=time.perf_counter(); p=prob(vec(sorted(f))); c=C.Counter()
    for k,z in enumerate(p): c[IN.get(labs[k],"nothing")]+=z
    a,cf=c.most_common(1)[0]; return a,round(cf,2),round((time.perf_counter()-t)*1000,2)
for q,g in H: print("indirect",q,"| want",g,"| got",one(q))
for q in Z:
    r=one(q)
    if r[0]!="nothing": print("NOTHING phrase fired:",q,r)
print("checked",len(H),"indirect",len(Z),"nothing")
