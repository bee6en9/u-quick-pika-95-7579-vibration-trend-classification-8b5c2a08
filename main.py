import json,math,os
from statistics import median as m
def c(t,v):
 M=max(v);p=[z for z in zip(t,v)if z[1]*10>M]
 T=[x[0]for x in p];n=len(T)
 if n<15 or T[-1]-T[0]<14:return'insufficient_data',None
 L=[math.log(y)for x,y in p];S=[m(L[max(0,i-2):i+3])for i in range(n)]
 E=m(S[:n//4]);F=m(S[-n//4:]);D=F-E
 P=max(S)
 if P-F>.35:return'spike_recovery',T[S.index(P)]
 if D>.1:
  X=lambda f:next(i for i in range(10,n)if S[i]>=E+f*D)
  A=X(.5);B=X(.8);e=X(.2)
  return('step_stable',T[A])if T[B]-T[A]<4 else('sustained_rise',T[e]-(T[B]-T[e])/3)
 return'no_change',None
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 d=json.load(open(I+'/'+f));l,o=c(*d.values())
 open(O+'/'+f[:-2]+'out','w').write(json.dumps({'label':l,'onset_time':o}))
