from pathlib import Path
from fractions import Fraction as Fr
from functools import lru_cache
from math import comb
import sys
import hashlib
names=['native339-pivot-surplus','native339-two-pivot-stock','native339-702-stock-exclusion','native446-cap-deficit','native339-no-three-leaf-prisms','native339-gram-interval']
args=sys.argv[1:];fs=range(9)
if args and args[-1].isdigit():fs=[int(args.pop())]
paths=list(map(Path,args))or[Path(__file__).resolve().parent.parent/('2027-01-02-'+k)/'census.py'for k in names];assert len(paths)==6
p=paths[0].resolve();assert hashlib.sha256(p.read_bytes()).hexdigest()=='f37fc81bb5c434d31171c479d20a8721fb8d18b188714e05fc0d8f4cfffd7a13'
sys.argv=list(map(str,paths))
ns={'__file__':str(p)};exec(p.read_text().split('start=')[0],ns)
g=ns['ctx']['ctx']['g'];price=ns['ctx']['ctx']['price'];ev=g['ev'];bounds=ns['bounds'];nl=ns['nlower'];ec=ns['edgecap']
def test(f,N,ret=True):
 y=2-2*f;B=21700*N-14992136-25064*y;profiles=set()
 for D in range(B//4753+1):
  for U in range(ev(g['u0'],(1,691-N,y,D),True),ev(g['u1'],(1,691-N,y,D))+1):
   V=(1,692-N,y,U-323,D);dq=ev(g['q0'],V);ib=ev(g['i0'],V,True);H=Fr(3023,77)+Fr(453,539)*y-Fr(340,539)*(N-702)+Fr(9,44)*D
   for d in range(min(D,dq,(B-4753*D)//588)+1):
    if ib+2*d>D:continue
    iL=max(0,ib+2*d,20+D+ev(g['i1'],(1,y,N,d),True),price(1,f,U,N,D))
    if iL>D or 3*iL>7*d:continue
    qm=min(dq-d,(B-4753*D-588*d)//4753)
    for M,a,q,gen,c,_ in g['patterns'](d):
     if q>qm or M<2*d-D or c>d or M>d:continue
     k=c-2*a;g3=M-a-k;g2=k-g3;g1=gen-k
     for Q in range(q,min(q+(d-c)//2,qm)+1):
      L=max(gen,iL,-((-H.numerator)//H.denominator)-Q,price(0,f,U,N,D)-Q)
      R=min(gen+min(D-M,2*(d-c-2*(Q-q))),2*d-4*Q,-price(2,f,U,N,D))
      if L>R:continue
      for I in range(L,R+1):
       if (I-gen)%2 or Q> -price(3,f,U,N,D,I):continue
       b5=max(0,I-gen-d+c+2*(Q-q))
       if Q<=1 and b5>ec(a)+ec(g2+g3):continue
       kl,kh,ql,qh=bounds(N,f,U,D,I)
       if not ql<=Q<=qh:continue
       for K in range(kl,kh+1):
        if (K-I-d)%2 or max(nl(j,f,U,D,I,Q,K)for j in (4,5))>N:continue
        Ereq=max(0,b5-ec(a)-ec(g2+g3))
        if Ereq and Q>=2:
         h=Q*(Q-1)//2;e=(Ereq+h-1)//h
         free=I+Q-2-2*e-1
         if not any(3*comb(aa,2)>=e and 3*comb(free-aa,2)>=e and aa*(free-aa)>=2*e for aa in range(2,free-1)):continue
        profiles.add((U,D,d,Q,q,g1,g2,g3,I,K,b5,Ereq))
        if ret:return profiles
 return profiles
start=[707,705,702,700,697,696,694,691,688];limit=[709,707,704,702,700,697,695,693,690]
for f in fs:
 n=start[f]
 while n<limit[f]:
  assert 21700*n-14992136-25064*(2-2*f)<1764172
  z=test(f,n)
  print('F',f,'N',n,'retained necessary tuple or empty:',z,flush=True)
  if z:break
  n+=1
 print('Bound',f,n,flush=True)
