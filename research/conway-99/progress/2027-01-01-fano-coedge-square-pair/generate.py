from pathlib import Path
import sys,collections,itertools,json
from itertools import combinations
P=Path.cwd();sys.path.insert(0,str(Path(sys.argv[2]).resolve()));import boards as b
V=b.V;xx=b.xx;hi=b.hi;f0=b.f0;cap=b.cap
def source(j):
 out={};A,B=b.central()
 for sq in ([None]if j==1 else [z for z in b.ss if z!=f0]):
  for v in b.bs if sq is None else [None]:
   for w in b.bs:
    X=[b.weak(v,x)if sq is None else b.rootcls(sq,x)for x in V]+[b.weak(w,x)for x in xx]
    C=[A,B,X];tab=b.cat(C,[4,2 if sq is None else 4,2]);assert tab
    rec=list(b.maps(C+[X],2 if j==1 else 3));key=min(k for k,_ in rec);per=[p for k,p in rec if k==key]
    for m in b.phys(C)[1]:out.setdefault((key,b.code(m,per)),(sq,C,tab,m))
 return list(out.values())
def cases(j):
 S=source(j);print('single',j,len(S),flush=True)
 for rid,(sq,C,tab,m)in enumerate(S):
  col=b.raw(m,C,4,tab);rr=list(b.lines(m,C,col,tab));e=b.elim(rr,None,len(col))
  if e is not None:continue
  U=(1<<len(col))-1
  for x,k in rr:
   if not k:U&=~x
  col=[(u,t)for c,(u,t)in enumerate(col)if U>>c&1 and t[2]<2]
  for f in b.bs if sq is None else [None]:
   for g in b.bs:
    H=[(b.weak(f,x)if sq is None else b.rootcls(f0,x),b.weak(g,x),b.sign(x))for x in V]
    shared={1:0,8:7}
    if sq is not None:
     for z in (0,1):
      y=next(y for y in f0-{1,8}if b.sign(y)==z);x=next(x for x in sq-{1,8}if b.sign(x)==z);shared[y]=x-1
    L=[x for x in V if x not in shared];idx=dict(shared,**{});idx.update({x:24+k for k,x in enumerate(L)})
    T=list(zip(*C))+[H[x-1]for x in L];h=len(T);M=m[:]+[0]*len(L)
    assert all(tuple(c[i]for c in C)==H[y-1]for y,i in shared.items())
    for x,y in combinations(V,2):
     if b.bb(x,y):M[idx[x]]|=1<<idx[y];M[idx[y]]|=1<<idx[x]
    # All pair-color marginal upper bounds on the whole support.
    if any(any(v>b.pop(a,0)[s][t]for (s,t),v in collections.Counter((z[i],z[k])for z in T).items())for (i,k),a in zip(combinations(range(3),2),(4,4 if sq else 2,2))):continue
    D=[]
    for x in L:
     known=sum(1<<idx[y]for y in shared if b.bb(x,y));mask=sum(1<<i for i in shared.values())
     D.append(sorted({u|M[idx[x]]for u,t in col if t==H[x-1]and (u&mask)==known}))
    if all(D):yield rid,T,M,D
def main(j):
 num=0
 with open(P/f'host{j}.dat','w')as out:
  for rid,T,M,D in cases(j):
   print(rid,len(T),file=out);print(*[z[0]+4*z[1]+16*z[2]for z in T],file=out);print(*M,file=out)
   for d in D:print(len(d),*d,file=out)
   num+=1
 print('surv',j,num,flush=True)
if __name__=='__main__':main(int(sys.argv[1]))
