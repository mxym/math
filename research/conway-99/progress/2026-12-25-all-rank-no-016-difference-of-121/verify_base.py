from stations import *
from pathlib import Path
import json
def verify_c8():
 # A labeled cyclic deficiency has exactly two indexed decks, conjugate by
 # rotation/reflection. Generate all block designs directly in this orientation.
 from itertools import combinations
 blocks=[bits(s)for s in combinations(range(8),4)]
 pp=list(combinations(range(8),2));rows=[[l for l,(i,j)in enumerate(pp)if (s>>i)&(s>>j)&1]for s in blocks]
 inc=[bits(i for i,r in enumerate(rows)if j in r)for j in range(28)]
 cmp=[bits(i for i,s in enumerate(blocks)if pc(b&s)<=2)for b in blocks]
 b0=[2-int((i-j)%8 in(1,7))for i,j in pp];out=set()
 def rec(b,available,sel):
  rr=[(pc(inc[i]&available)-z,z,i)for i,z in enumerate(b)if z]
  if not rr:out.add(tuple(sorted(blocks[i]for i in sel)));return
  spare,z,i=min(rr)
  if spare<0:return
  for q in combinations(inds(available&inc[i]),z):
   if z==2 and not(cmp[q[0]]>>q[1]&1):continue
   u=b.copy();a=available
   for t in q:
    a &=cmp[t]
    for j in rows[t]:
     u[j]-=1
     if u[j]==0:a &=~inc[j]
   if min(u)>=0:rec(u,a,sel+q)
 rec(b0,(1<<len(blocks))-1,())
 rep=tuple(sorted(Y))
 images={tuple(sorted(pa(b,tuple((shift+sgn*i)%8 for i in range(8)))for b in rep))for shift in range(8)for sgn in(-1,1)}
 assert len(out)==2 and images==out
def equiv(a,b):
 k,r,p,N=a;k2,s,q,M=b;assert k==k2
 def transform(g,h):
  c,d,x,y,Z=r;sc,sd,sx,sy,Z2=s
  if pa(c,g)!=sd or pa(d,h)!=sc or g[x]!=sy or h[y]!=sx:return False
  z=[(pa(yy,h),pa(xx,g))for xx,yy in Z]
  for perm in permutations(range(len(z))):
   if any(z[i]!=Z2[j]for i,j in enumerate(perm)):continue
   if sorted((pa(yy,h),pa(xx,g),pa(zz,perm))for xx,yy,zz in p)==sorted(q):return True
  return False
 for g in permutations(range(8)):
  z=[pa(b,g)for b in Y]
  if set(z)==set(X)and transform(g,tuple(X.index(o)for o in z)):return True
 return False
def main():
 verify_c8();D=list(boards());assert len(D)==23
 assert [k for k in(5,6)for _ in pat(k)].count(5)==392 and len(list(pat(6)))==100
 assert len(list(raw(5)))==287 and len(list(raw(6)))==94
 assert [sum(1 for z in raw(k)for p in ex(*z))for k in(5,6)]==[40,9]
 assert sum(z[0]==5 for z in D)==18
 L=json.loads(Path(__file__).with_name('prices.json').read_text())
 assert [v[0]for v in L]==list(range(4,23))
 S=0
 for j,l,price in L:
  k,r,p,N=D[j];C,B=columns(k,r,p,N);assert l==len(C) and all(type(a)is int and 0<=a<len(B)and type(g)is int for a,g in price)
  z=dict(price);assert len(z)==len(price)and sum(z.get(i,0)*v for i,v in enumerate(B))<0
  assert all(sum(z.get(i,0)for i in col)>=0 for col in C);S+=l
 assert equiv(D[0],D[3])and equiv(D[1],D[2])
 for k,(c,d,a,b,Z),P,N in D[:4]:
  assert len(Z)==2 and all(pc(x)==pc(y)==1 for x,y in Z)
  assert all(not(x&c and y&d)for x,y in Z)
  assert sorted(pc(x) for x,y,z in P)==[0]*2+[1]*8+[2]
  p0=(255^c)|bits(range(18,29));n0=d<<8|bits((16,17))
  p1=(255^d)<<8|bits(range(18,29));n1=c|bits((16,17))
  E=[[z for z in inds(n)if N[z]&n]for n in(n0,n1)]
  assert not set(E[0]).intersection(E[1])
  hats=[N[x]&N[y]for x,y in E]
  assert all(pc(h)==1 and h&p0&p1 for h in hats)and hats[0]!=hats[1]
 print('PASS: two labeled C8 decks in one orbit; 287+94 common-negative placements, 40+9 positive completions, 18+5 physical-codegree boards; 19 exact prices on',S,'columns. Four labeled boards remain (paired under exchange into at most two shapes).')
if __name__=='__main__':main()
