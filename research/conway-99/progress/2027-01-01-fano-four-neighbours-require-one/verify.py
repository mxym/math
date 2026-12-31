from pathlib import Path
from itertools import product,combinations,permutations
from collections import Counter
from importlib.util import spec_from_file_location,module_from_spec
import sys
def load(p):
 sp=spec_from_file_location('dep',p);q=module_from_spec(sp);sp.loader.exec_module(q);return q
def verify(base,books):
 F=load(base/'verify.py');mm=F.mm;dot=F.dot;I=range(7);H=range(7,14);V=range(14);T=range(5);pairs=list(combinations(T,2))
 A=lambda i,j:int((i<7)!=(j<7) and ((i%7+1)&(j%7+1)).bit_count()%2)
 Q=[{a,b,c,d}for(a,b),(c,d)in product(combinations(I,2),combinations(H,2))if all(A(u,v)for u,v in product((a,b),(c,d)))]
 packs4=[z for z in combinations(range(21),4)if all(len(Q[i]&Q[j])<=1 for i,j in combinations(z,2))]
 packs=[z for z in combinations(range(21),5)if all(len(Q[i]&Q[j])<=1 for i,j in combinations(z,2))]
 assert len(packs4)==105 and all(sum(set(x)<set(y)for y in packs)==1 for x in packs4)
 old=packs[0];X=[Q[i]for i in old];W=[]
 for x in X:
  r=[{a,b}for a,b in product(I,H)if not({a,b}&x)and all(not A(a,j)and not A(b,j)for j in x|{a,b})];assert len(r)==1;W+=r
 reps=set();group=set()
 for a,b,c in permutations(range(1,8),3):
  g=[(a if i&1 else 0)^(b if i&2 else 0)^(c if i&4 else 0)for i in range(1,8)]
  if len(set(g))!=7:continue
  v=[next(t for t in range(1,8)if all(((t&gi).bit_count()-(j&i).bit_count())%2==0 for i,gi in enumerate(g,1)))for j in range(1,8)]
  pp=[u-1 for u in g]+[u+6 for u in v]
  for ds in (0,7):
   f=[(u+ds)%14 for u in pp];assert all(A(i,j)==A(f[i],f[j])for i in V for j in V)
   to=tuple(Q.index({f[t]for t in x})for x in X);reps.add(tuple(sorted(to)))
   if tuple(sorted(to))==old:group.add(tuple(old.index(i)for i in to))
 assert reps==set(packs)and len(packs)==21
 rem={frozenset(g[k]for g in group)for k in T};assert rem=={frozenset([0,1,3,4]),frozenset([2])}
 A0=[[27*(i==j)+1-9*A(i,j)for j in V]for i in V];I0=[[(19+105*(i==j)if (i<7)==(j<7)else 9+35*A(i,j))for j in V]for i in V]
 A1=[[396*(i==j)-18+99*A(i,j)+693*(1 if (i<7)==(j<7)else -1)for j in V]for i in V];I1=[[(10649 if i==j else -1111 if (i<7)==(j<7)else 2189-2940*A(i,j))for j in V]for i in V]
 for A2,I2,m in [(A0,I0,63*35),(A1,I1,693*5880)]:assert mm(A2,I2)==[[m*(i==j)for j in V]for i in V]
 board=load(Path(__file__).resolve().with_name('boards.py'));res=Counter();dist=Counter()
 for omit in (0,2):
  L=[i for i in T if i!=omit];Z=[X[i]for i in L];W0=[W[i]for i in L];R=range(4);P=list(combinations(R,2))
  ss=[[int(t in x)for t in V]for x in Z];ww=[[int(t in x)for t in V]for x in W0];f=[[v*(1 if t<7 else -1)for t,v in enumerate(r)]for r in ss]
  Y0=f+[[-4+9*u+18*w for u,w in zip(x,b)]for x,b in zip(ss,ww)];Y1=[[198*u-18-66*w for u,w in zip(x,b)]for x,b in zip(ss,ww)]
  p0=mm(mm(Y0,I0),list(zip(*Y0)));p1=mm(mm(Y1,I1),list(zip(*Y1)))
  screening=board.boardfilter(A,Z,W0,[[0]*4 for _ in R],books)
  for z in product(*[( (2,)if Z[i]&Z[j]else(2,-2))for i,j in P]):
   M=[[14*int(i==j)for j in R]for i in R];K=[[70 if i==j else -2 for j in R]for i in R]
   for (i,j),v in zip(P,z):M[i][j]=M[j][i]=v
   H0=[[35*(M[i][j]if i<4 and j<4 else 63*K[i-4][j-4]if i>=4 and j>=4 else 0)-p0[i][j]for j in range(8)]for i in range(8)]
   H1=[[5880*77*(693*abs(M[i][j])-1372-11*K[i][j])-p1[i][j]for j in R]for i in R]
   if not F.psd(H0)or not F.psd(H1):res['gram']+=1;dist[omit,'gram']+=1;continue
   assert not screening(M);res['board']+=1;dist[omit,'board']+=1
 assert res=={'gram':13,'board':7}
 print('PASS',len(packs4),len(packs),sorted(map(sorted,rem)),dict(dist),dict(res))
if __name__=='__main__':verify(Path(sys.argv[1]),Path(sys.argv[2]))
