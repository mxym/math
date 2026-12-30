from pathlib import Path
from itertools import permutations,product,combinations
from fractions import Fraction as F
from math import lcm,gcd
from functools import reduce
from collections import defaultdict
import json
P=Path(__file__).resolve().parent
PER=list(permutations(range(3)));types=list(product(PER,repeat=2));edges=list(combinations(range(3),2));inc=[[e for e in edges if i in e]for i in range(3)]
ix=[i for i in range(18)if i%6!=5]
def loc(v,i,e,k):
 return k if e==inc[i][0] else v[i][k//3][k%3]+3*(k//3)
def change(v,pi,b,r):
 out=[];p=[]
 for i in pi:
  E=sorted(inc[i],key=lambda e:tuple(sorted(pi.index(j)for j in e)))
  def pn(e):
   s=b>>edges.index(e)&1
   return [loc(v,i,e,(k^s if k<2 else 2)+3*(l^(r>>i&1))) for l in (0,1)for k in range(3)]
  a,c=map(pn,E);p.extend(6*i+x for x in a)
  out.append(tuple(tuple(a[3*l:3*l+3].index(h)for h in c[3*l:3*l+3])for l in (0,1)))
 return tuple(out),p
def graph(v):
 nb=[sum(1<<j for j in range(18)if i!=j and i//3==j//3)for i in range(18)]
 for e in edges:
  i,j=e
  for t,a,b in product((0,1),repeat=3):
   a=6*i+loc(v,i,e,t+3*a);b=6*j+loc(v,j,e,t+3*b)
   nb[a]|=1<<b;nb[b]|=1<<a
 return tuple(nb)
def graphs():
 seen=set();ng=0
 for v in product(types,repeat=3):
  if v in seen:continue
  g=graph(v);orb=set()
  for pi,b,r in product(PER,range(8),range(8)):
   w,p=change(v,pi,b,r)
   if w in orb:continue
   gw=graph(w);assert all(((g[p[i]]>>p[j])^(gw[i]>>j))&1==0 for i,j in combinations(range(18),2));orb.add(w)
  assert not(orb&seen);seen.update(orb);ng+=1;yield g
 assert ng==273 and len(seen)==36**3
def inv(U):
 n=len(U);M=[[F(x)for x in r]+[F(i==j)for j in range(n)]for i,r in enumerate(U)]
 for i in range(n):
  p=M[i][i]
  if p<=0:return None
  M[i]=[x/p for x in M[i]]
  for j in range(n):
   if j!=i:
    a=M[j][i]
    if a:M[j]=[x-a*y for x,y in zip(M[j],M[i])]
 den=lcm(*(x.denominator for r in M for x in r[n:]));return [[int(x*den)for x in r[n:]]for r in M],den
def checkedprice(nb,A,price,mode):
 # Input rows [0/mass,1-set,2-set], their negatives, triple upper and possibly lower.
 tr=list(combinations(range(18),3));ss=[()]+[(i,)for i in range(18)]+list(combinations(range(18),2))
 flags=lambda t:any(nb[i]>>j&1 for i,j in combinations(t,2))
 mk=lambda t:sum(1<<i for i in t)
 rows=[(mk(t),1,99 if not t else 22 if len(t)==1 else 1 if flags(t)else 8)for t in ss]
 rows+= [(m,-1,-a)for m,s,a in rows]
 for t in tr:
  m=mk(t);sm=flags(t);rows.append((m,1,1 if sm else 4))
  if not sm:rows.append((m,-1,-3))
 w,claimed=price;assert len({j for j,a in w})==len(w)and all(0<=j<len(rows)and type(a)==int and a>0 for j,a in w)
 dcost=defaultdict(int);rhs=0
 for j,a in w:m,s,b=rows[j];dcost[m]+=s*a;rhs+=a*b
 terms=[(m,c)for m,c in dcost.items()if c];H,D=A
 base=[u for u in range(64)if (u&7).bit_count()==(u>>3).bit_count()and(mode=='wide'or u!=63)]
 # Preset each of three block rows, so energies combine from six small bilinear tables.
 Y=[[tuple((9*(u>>j&1)-2)if l==g else 0 for l in range(3)for j in range(5))for u in base]for g in range(3)]
 W=[[tuple(sum(hz*zz for hz,zz in zip(hr,y))for hr in H)for y in v]for v in Y]
 def dot(a,b):return sum(x*y for x,y in zip(a,b))
 D0=[[dot(a,b)for a,b in zip(Y[j],W[j])]for j in range(3)]
 X=[[[2*dot(a,b)for b in W[j]]for a in Y[i]]for i,j in ((0,1),(0,2),(1,2))]
 forbidden=[mk(t)for t in tr if all(nb[i]>>j&1 for i,j in combinations(t,2))]if mode!='wide'else []
 gap=-rhs;cols=0
 for i,j,k in product(range(len(base)),repeat=3):
  E=D0[0][i]+D0[1][j]+D0[2][k]+X[0][i][j]+X[1][i][k]+X[2][j][k]
  if E>28*D:continue
  b=base[i]|base[j]<<6|base[k]<<12
  if any((b&m)==m for m in forbidden):continue
  ub=99 if E<=D else min(99,27*D//(E-D));cols+=1
  c=sum(c for m,c in terms if (b&m)==m)
  gap+=min(0,c)*ub
 assert gap>0 and gap==claimed,(gap,claimed)
 return cols,len(w),gap
def main():
 data=json.loads((P/'proofs.json').read_text());fields=data['labels'];prices=data['prices'];pos=0;extra=0;count=terms=0;minimum=None;allg=0
 for nb in graphs():
  allg+=1;h=[[22 if i==j else(-5 if (nb[i]>>j)&1 else 4)for j in range(18)]for i in range(18)]
  A=inv([[h[i][j]for j in ix]for i in ix])
  if not A:continue
  k=str(pos);pos+=1
  assert not any(all((nb[i]>>j)&1 for i,j in combinations(u,2))for u in combinations(range(18),4))
  if k in fields:
   a=fields[k];assert len(a)==15 and all(type(x)==int for x in a)
   q=(2*sum(a))%9;assert q==2
   b=[sum(h[i][j]*v for i,v in zip(ix,a))for j in range(18)]
   assert sum(t*b[i]for t,i in zip(a,ix))==22 and b not in h;extra+=1
  else:
   m,p=prices[k];cols,t,g=checkedprice(nb,A,p,m);count+=cols;terms+=t;minimum=g if minimum is None else min(g,minimum)
 assert pos==len(fields)+len(prices)==146 and allg==273
 print('PASS 46656 marked triple ports -> 273 diagram orbits -> 146 positive-definite bases;',extra,'explicit extra native labels;',len(prices),'strict station diagrams;',count,'columns,',terms,'positive terms, min gap',minimum)
if __name__=='__main__':main()
