import json,os,re
W=lambda s:re.findall(r"\w+",s)
def N(s):return[w for w in W(s)if w!="I"and w[0].isupper()]
M={"happy":"yay","sad":"hug","tired":"nap","anxious":"calm","angry":"vent","excited":"hype","lonely":"alone","bored":"game"}
for f in os.listdir("/input"):
 c=json.load(open("/input/"+f))
 mw={w.lower()for w in W(c["message"])if len(w)>2}
 R=[]
 for h in c["history"]:
  if h[0]=="u"and any(2<len(w)and w.lower()in mw for w in W(h[6:])):
   for n in N(h[6:]):
    if n not in R:R+=[n]
 m=M[c["mood"]]
 r=c["name"]+" "+m+(" "+" ".join(R)if R else"")
 cp=[h[11:]for h in c["history"]if h[0]=="c"]
 if cp and[w.lower()for w in W(r)]==[w.lower()for w in W(cp[-1])]:r+=" "+m
 rem=[];s=""
 for n in N(c["message"]):
  if len(s)+len(n)>99:rem+=[s];s=n
  elif n not in s.split():s=(s+" "+n).strip()
 if s:rem+=[s]
 open("/output/"+f[:-2]+"out","w").write(json.dumps({"reply":r,"remember":rem}))
