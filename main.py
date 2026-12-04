import json,os,re
W=re.compile(r"\w+").findall
M="yay hug nap calm vent hype visit game".split()
K="apadirnxngxconor"
E=lambda s:[w.lower()for w in W(s)]
N=lambda s:[w for w in W(s)if w[0].isupper()]
def A(d):
 s=d["message"]
 m={w for w in E(s)if w[2:]}
 R=[];C=""
 for h in d["history"]:
  if h[:1]=="u"and m&set(E(h[6:])):R+=N(h[6:])
  elif h[:1]=="c":C=h[11:]
 r=" ".join(["oh",d["name"],M[K.find(d["mood"][1:3])//2]]+R)
 if E(r)==E(C):r+=" ok"
 return{"reply":r,"remember":N(s)}
G=os.getenv;I=G("MAKEFUN_INPUT_DIR","/input");O=G("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(O,511,1)
for f in os.listdir(I):
 if f[-3:]==".in":open(O+"/"+f[:-3]+".out","w").write(json.dumps(A(json.load(open(I+"/"+f,"rb"))))+"\n")
