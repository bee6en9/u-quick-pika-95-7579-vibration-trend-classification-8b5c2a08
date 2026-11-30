import json,math,os
from statistics import median as M
def c(d):
 t=d["timestamps"];v=d["values"];m=max(v) if v else 0
 a=[(x,y) for x,y in zip(t,v) if y*10>m]
 if len(a)<15 or a[-1][0]-a[0][0]<14:return{"label":"insufficient_data","onset_time":None}
 s=[x for x,_ in a];g=[math.log(y) for _,y in a];n=len(g)
 w=[M(g[max(0,i-2):i+3]) for i in range(n)];q=n//4
 b=M(w[:q]);f=M(w[-q:]);D=f-b;p=max(w)
 if p-f>.35:return{"label":"spike_recovery","onset_time":s[w.index(p)]}
 if D>.1:
  F=lambda h:next((i for i in range(10,n) if w[i]>=h),-1)
  A=F(b+.5*D);B=F(b+.8*D);e=F(b+.2*D)
  if min(A,B,e)<0:return{"label":"no_change","onset_time":None}
  if s[B]-s[A]<4:return{"label":"step_stable","onset_time":s[A]}
  return{"label":"sustained_rise","onset_time":s[e]-(s[B]-s[e])/3}
 return{"label":"no_change","onset_time":None}
i=os.environ.get("MAKEFUN_INPUT_DIR","/input");o=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(o,exist_ok=True)
for fn in sorted(os.listdir(i)):
 if fn.endswith(".in"):
  with open(os.path.join(i,fn)) as f:d=json.load(f)
  with open(os.path.join(o,fn[:-3]+".out"),"w") as f:json.dump(c(d),f)
