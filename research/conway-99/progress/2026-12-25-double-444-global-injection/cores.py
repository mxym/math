from profiles import profiles
from itertools import combinations
from collections import Counter
import sys,time
def run(data,sample=False):
 a,g,fs,Q,R=data;op=[profiles(*data,n,True) for n in range(2)]
 F0,F1=(p[0] for p in op); f0=set(F0);f1=set(F1)
 X=sorted(f0-f1-set(R));Y=sorted(f1-f0-set(R));assert len(X)==len(Y)==10
 c=[len(p[1])for p in op]+[0]*4
 def cv(m,F):return sum(1<<i for k,i in enumerate(F)if(m>>k)&1)
 out = {}
 for s0,d0 in op[0][1]:
  DD={y:sorted(d0[y]) for y in Y}
  for s1,d1 in op[1][1]:
   c[2]+=1
   E={x:sorted(d1[x])for x in X}
   def rec(aD,aE):
    while True:
     ch=False
     for i in Y:
      v=aD[i]
      for j in X:
       bi=1<<F0.index(j);bj=1<<F1.index(i)
       aY={bool(m&bi)for m in v}; aX={bool(m&bj)for m in aE[j]}
       if not aY&aX:return
       if aY-aX:
        v=[m for m in v if bool(m&bi) in aX];aD[i]=v;ch=True
       if aX-aY:
        aE[j]=[m for m in aE[j]if bool(m&bj)in aY];ch=True
     if not ch:break
    for S,d,stock in ((Y,aD,s0),(X,aE,s1)):
     forced=Counter(d[i][0] for i in S if len(d[i])==1)
     if any(stock[m]<v for m,v in forced.items()):return
    opts=[(len(v),i,k)for k,d in enumerate((aD,aE))for i,v in d.items()if len(v)>1]
    if opts:
     size,i,k=min(opts)
     for m in (aD,aE)[k][i]:
      bD=aD.copy();bE=aE.copy();(bD,bE)[k][i]=[m];rec(bD,bE)
    else:
     c[3]+=1; key=tuple(aD[i][0]for i in Y)
     if key not in out:
      aa=a[:]
      for i,m in zip(Y,key):
       for j in X:
        if m>>(F0.index(j))&1:aa[i]|=1<<j;aa[j]|=1<<i
      valid=all((aa[i]&aa[j]).bit_count()<=2-(aa[i]>>j&1)for i,j in combinations(range(99),2))
      if valid:
       for i in f0|f1:
        G=sum(1<<j for j in range(99)if g[j])
        for S in (195,60):
         T=sum(1<<j for j in range(8,60)if (aa[j]&S).bit_count()==2)
         if (aa[i]&G).bit_count()+2*(aa[i]&T).bit_count()>8+12*(i<8 and (S>>i)&1):valid=False
      out[key]=valid
     if out[key]:c[4]+=1
   rec(DD.copy(),E.copy())
 c[5]=sum(out.values());return c,out
