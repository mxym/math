"""Independent exact integer verification of every supplied full f610 cut."""
import gzip,sys
from functools import cache
from itertools import combinations
lines=open(sys.argv[1]).read().splitlines();k=7
def row(i):return list(map(int,lines[i].split()))
N=row(0)[0];d=row(1);r=row(2);hs=row(3);X=[set(row(5+i)) for i in range(N)]
Q=[row(5+N+i)for i in range(36)];W=[row(41+N+i)for i in range(36)]
nb=[[2-int(a in x)-sum(W[a][b]for b in x)for a in range(36)]for x in X]
D=[-4*h-sum(r[a]for a in x) for h,x in zip(hs,X)]
def T(n):return n*(n+1)//2
@cache
def coeff(mask):
 S=[i for i in range(36)if mask>>i&1]
 return S,sum(d[a]for a in S),sum(Q[a][b]for a,b in combinations(S,2))
blocked={};count=0
with gzip.open(sys.argv[2],'rt')as fin:
 for ln in fin:
    x,y,e,s,t,v,mask=map(int,ln.split())
    assert 0<=x<y<N and e in (0,1) and abs(s)==1 and 0<=mask<2**36
    assert not(blocked.get((x,y),0)&(1<<e));blocked[x,y]=blocked.get((x,y),0)|(1<<e)
    S,ds,qs=coeff(mask);xa=sum(a in X[x]for a in S);ya=sum(a in X[y]for a in S)
    base=k-T(s*hs[x])-T(s*hs[y])-s*(t*(D[x]-e*hs[y])+v*(D[y]-e*hs[x]))+(8-e)*(T(-t)+T(-v))+t*v*(2-e-len(X[x]&X[y]))
    direct=base-s*(ds-hs[x]*xa-hs[y]*ya)+t*(sum(nb[x][a]for a in S)-e*ya)+v*(sum(nb[y][a]for a in S)-e*xa)+qs-T(xa-1)-T(ya-1)
    assert direct<0,(x,y,e,S,direct);count+=1
opt=[i for i in range(N)if hs[i]==1 and 1-k<=4+sum(r[a]for a in X[i])<=k]
stats=[0]*4
for i,j in combinations(opt,2):
 A=X[i]&X[j]
 if len(A)>2 or any(Q[a][b]<2 for a,b in combinations(A,2)):continue
 edge=len(A)<2 and all(nb[j][a]for a in X[i]) and all(nb[i][a]for a in X[j])
 allowed=1+(2 if edge else 0);bad=blocked.get((i,j),0)
 assert not(bad&~allowed);stats[allowed&~bad]+=1
print('verified witnesses',count,'positive words',len(opt),'endpoint masks',stats)
assert (count,len(opt),stats)==(94401,891,[76003,150387,680,45933])
