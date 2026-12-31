from pathlib import Path
exec(compile(Path(__file__).with_name("core.py").read_text(), "core.py", "exec"), ns := {"__name__":"core"})
globals().update({k:v for k,v in ns.items() if not k.startswith("_")})
from itertools import combinations
import json,sys,math
def columns(c):
 t,H,bl,A=c;n=23
 co={(i,j):2-(A[i]>>j&1)-pc(A[i]&A[j]) for i,j in C(range(n),2)}
 pairs={p:i for i,p in enumerate(co)};rhs=[16,30,30]+[14-pc(row) for row in A]+[4*(4-(4 if i<3 else 0))-4*pc(A[i]&7) for i in range(n)]+list(co.values())
 for e in (0,1,-1):
  side=range(3,6) if e==1 else range(3) if e==-1 else ()
  for d in range(len(side)+1):
   for f in C(side,d):
    for E in C(range(6,23),d+2):
     S=f+E;S2=list(C(S,2));M=mask(S)
     if any(co[i,j]==0 for i,j in S2) or any(pc(M&a)>2-(M>>i&1) for i,a in enumerate(A)):continue
     ix=[(0 if e==0 else 1 if e==1 else 2),*[3+i for i in S],*[3+2*n+pairs[p] for p in S2]]
     if e!=-1:ix += [3+n+i for i in S]*(1+e)
     yield rhs,ix
def check():
 from pathlib import Path
 W=json.loads(Path(__file__).with_name('prices.json').read_text());lst=list(allcharts());assert [sum(x[0]==j for x in lst) for j in range(3)]==[1,14,0]
 n=0;gap=[]
 for i,w in W.items():
  c=lst[int(i)];cost=dict(map(tuple,w));t=0
  for b,x in columns(c):
   assert sum(cost.get(j,0) for j in x)>=0;t+=1
  g=-sum(b[k]*v for k,v in cost.items());assert g>0;gap.append(g);n+=t
 assert sorted(map(int,W))==[1,2,3,11,12,13,14]
 print('PASS 15→8, seven integral prices,',n,'complete actual star columns, coefficients',sum(map(len,W.values())),'gap',min(gap))
if __name__=='__main__':check()
