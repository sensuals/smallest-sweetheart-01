import json,os,re
W=re.compile(r"\w+").findall
for f in os.listdir("/input"):
 a,m,H,s=json.load(open("/input/"+f,"rb")).values()
 mw={w.lower()for w in W(s)if len(w)>2};R=set();p=[]
 for h in H:
  if h<"d":p=W(h[11:].lower())
  elif mw&{*map(str.lower,W(h[6:]))}:R|={n for n in W(h[6:])if n[0].isupper()}
 m=",vent,yay,,,,hug,,,nap,calm,hype,,alone,game".split(",")[sum(m.encode())%17]
 r=" ".join([a,m]+sorted(R))
 if W(r.lower())==p:r+=" "+m
 rem=re.findall(r".{1,99} "," ".join(sorted({n for n in W(s)if n[0].isupper()}))+" ")
 open("/output/"+f[:-2]+"out","w").write(json.dumps({"reply":r,"remember":rem}))
