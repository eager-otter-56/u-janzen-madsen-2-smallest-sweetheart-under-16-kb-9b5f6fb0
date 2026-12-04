import json,os,re
W=re.compile(r"\w+").findall
L=lambda s:W(s.lower())
N=lambda s:[w for w in W(s)if w[0].isupper()]
def A(d):
 s=d["message"];m={w for w in L(s)if w[2:]}
 R=[];C=""
 for h in d["history"]:
  if h[:1]>"c"and m&set(L(h[6:])):R+=N(h[6:])
  elif h[:1]=="c":C=h[11:]
 r=" ".join(["o",d["name"],"yay,hug,nap,calm vent,hype,visit,game".split(",")["hstaelb".find(d["mood"][0])]]+R)
 if L(r)==L(C):r+=" ok"
 return{"reply":r,"remember":N(s)}
G=os.getenv;I=G("MAKEFUN_INPUT_DIR","/input");O=G("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(O,511,1)
for f in os.listdir(I):
 if f[-3:]==".in":open(O+"/"+f[:-3]+".out","w").write(json.dumps(A(json.load(open(I+"/"+f,"rb"))))+"\n")
