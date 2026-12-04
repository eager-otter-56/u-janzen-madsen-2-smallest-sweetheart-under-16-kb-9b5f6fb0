import json,os,re
from pathlib import Path as P
W=re.compile(r"[^\W_]+").findall
M="yay hug nap calm vent hype visit game".split()
K="hy sd td as ay ed ly bd".split()
D=lambda a:[*dict.fromkeys(a)]
E=lambda s:[w.lower()for w in W(s)]
def N(s):return[w for w in W(s)if w!="I"and w[0].isupper()]
def A(d):
 m={w for w in E(d["message"])if len(w)>2}
 R=[];C=""
 for h in d["history"]:
  if h[:5]=="user:":
   t=h[6:]
   if any(len(w)>2 and w in m for w in E(t)):R+=N(t)
  elif h[:10]=="companion:":C=h[11:]
 r=" ".join(["oh",d["name"],M[K.index(d["mood"][0]+d["mood"][-1])]]+D(R))
 if E(r)==E(C):r+=" ok"
 q=D(N(d["message"]))
 return{"reply":r,"remember":[" ".join(q)]if q else[]}
I=P(os.environ.get("MAKEFUN_INPUT_DIR","/input"));O=P(os.environ.get("MAKEFUN_OUTPUT_DIR","/output"));O.mkdir(parents=1,exist_ok=1)
for p in I.glob("*.in"):(O/(p.stem+".out")).write_text(json.dumps(A(json.loads(p.read_text("utf-8"))))+"\n","utf-8")
