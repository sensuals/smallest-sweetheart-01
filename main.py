import json,os,re
W=re.compile(r"\w+").findall
for f in os.listdir("/input"):
 a,m,H,s=json.load(open("/input/"+f,"rb")).values()
 S=W(s);mw=set(map(str.lower,S));R=set();p=""
 for h in H:
  if h[0]=="c":p=h[11:]
  else:
   u=W(h[6:])
   if mw&{w.lower()for w in u if 2<len(w)}:R|={n for n in u if n[0].isupper()}
 m=",vent,yay,,,,hug,,,nap,calm,hype,,alone,game".split(",")[sum(m.encode())%17]
 r=" ".join([a,m]+sorted(R))
 if[*map(str.lower,W(r))]==[*map(str.lower,W(p))]:r+=" "+m
 rem=re.findall(r".{1,99} "," ".join(sorted({n for n in S if n[0].isupper()}))+" ")
 open("/output/"+f[:-2]+"out","w").write(json.dumps({"reply":r,"remember":rem}))
