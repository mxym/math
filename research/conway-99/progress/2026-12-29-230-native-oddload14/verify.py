from itertools import combinations,product,combinations_with_replacement
from collections import Counter
from math import comb
import base64,gzip,json,runpy,sys
from pathlib import Path
here=Path(__file__).resolve().parent
ops=runpy.run_path(str(here/'generate.py'))
pops=('01121220211111112111111111111112','01122111211102202111111111111112','01212102210211202111022011111112')
def members(j,high):
 n=list(map(int,pops[j-1]));Y=set();M=ops['maps'](n)
 if high:Y=ops['configs'](n)
 else:
  for e in range(16):
   h={tuple(z[u^e]for u in range(32))for z in ops['gen']([n[u^e]for u in range(32)])}
   assert h.isdisjoint(Y);Y|=h
 total=len(Y);reps=[]
 while Y:
  w=min(Y);orb={tuple(w[u]for u in m)for m in M};assert orb<=Y;Y-=orb;reps.append(w)
 assert (total,len(M),len(reps))==([(560,12,67),(272,8,45),(45,10,6)],[(22,12,6),(20,8,7),(10,10,1)])[high][j-1]
 return n,reps
def check_switching():
 for size in (4,5):
  for vv in product((-1,1),repeat=comb(size-1,2)):
   edges={(0,i):1 for i in range(1,size)}|dict(zip(combinations(range(1,size),2),vv))
   def sg(i,j):return edges[tuple(sorted((i,j)))]
   good=all(sg(i,k)-sg(k,l)*sg(i,l)-sg(i,j)*sg(j,k)+sg(i,j)*sg(k,l)*sg(j,l)==0 for i,j in edges for k,l in edges if len({i,j,k,l})==4)
   assert good==all(v==1 for v in vv)
def verify(n,c,high,price):
 d=[[1-2*(u>>i&1)for i in range(5)]for u in range(32)]+[[0]*5 for k in range(4)]+[[2*(1 if k<5 else -1)*int(k%5==i)for i in range(5)]for k in range(10)]
 z=[-1]*32+[2,-2,0,0]+[0]*10
 sums=[sum(c[u]*d[u][i]for u in range(32))for i in range(5)]
 h=next((i for i in range(5)if abs(sums[i])==14),None)
 assert high==(h is not None)
 J=[i for i in range(5)if i!=h];assert all(sums[i]==0 for i in J)
 ori=next(s for s in product((1,-1),repeat=5)if s[J[0]]==1 and (h is None or sums[h]*s[h]==14) and all(sum(c[u]*d[u][i]*d[u][j]for u in range(32))*s[i]*s[j]==-2 for i,j in combinations(J,2)))
 d=[[v*s for v,s in zip(row,ori)]for row in d]
 c=list(c)+[0,high,0,0]+[0]*10
 types=[v for v in range(32)if n[v]>c[v]]+list(range(36,46))+([32,33,34]if high else [34])
 N={v:n[v]-c[v]for v in types if v<32};N.update({v:1 for v in range(36,46)})
 if high:N.update({32:3,33:6,34:36})
 else:N[34]=45
 assert sum(N.values())==77
 C=[u for u in range(46)if c[u]];rows=[];rhs=[]
 def row(k,b):rows.append(k);rhs.append(b)
 for v in types:row(('n',v),N[v])
 for a,u in enumerate(C):
  row(('degree',u),14*c[u])
  for i in range(5):row(('eig',u,i),-4*d[u][i]*c[u])
  if high:row(('ez',u),(-4*z[u]-8)*c[u])
  if c[u]==2:row(('pair',u,u),2)
  for v in C[:a]:row(('pair',u,v),2*c[u]*c[v])
 start=len(rows);axes=[]
 for i,j in combinations(range(5),2):
  for s,t in product((-1,1),repeat=2):
   ky=(i,j,s,t);short=i in J and j in J and s!=t
   if short:row(('double',)+ky,1)
   row(('shore',)+ky,2);axes.append((ky,short))
 assert len({i for i,x in price})==len(price) and all(type(i)==type(v)==int and 0<=i<len(rows) and v!=0 and(i<start or v>0)for i,v in price)
 pp=[0]*len(rows)
 for i,v in price:pp[i]=v
 score=dict(zip(rows,pp));gap=-sum(x*y for x,y in zip(rhs,pp));assert gap>0
 kept=0
 for k in range(5):
  for B in combinations_with_replacement(C,k):
   b=Counter(B)
   if any(v>c[u]for u,v in b.items()):continue
   X=[sum(d[u][i]for u in B)for i in range(5)]
   base=sum(score['degree',u]for u in B)+sum(score['pair',B[j],B[i]]for i,j in combinations(range(k),2))
   eig=[sum(score['eig',u,i]for u in B)for i in range(5)]
   if high:ez=sum(score['ez',u]for u in B)
   ys=[sum(s*d[u][i]+t*d[u][j]==2 for u in B)for (i,j,s,t),short in axes]
   for v in types:
    if v<32 and any(u<32 and (u^v).bit_count()<=1 for u in B):continue
    g=[3*a+x for a,x in zip(d[v],X)]
    if high:g[h]-=2
    l=[g[i]for i in J]
    if max(l)-min(l)>4:continue
    if high:
     zz=3*z[v]+sum(z[u]for u in B)+4;det=354*186-126**2
     A=186*zz**2-252*zz*g[h]+354*g[h]**2
     if 7*(38*60*A+det*(38*sum(x*x for x in l)-7*sum(l)**2))>2*det*38*60:continue
    elif 315*sum(x*x for x in l)-49*sum(l)**2>5400:continue
    val=base+score['n',v]+sum(i*j for i,j in zip(eig,d[v]))+(ez*z[v]if high else 0)
    for (ky,short),e in zip(axes,ys):
     i,j,s,t=ky
     if short and s*g[i]+t*g[j]==4:val+=score[('double',)+ky]
     if s*d[v][i]+t*d[v][j]==2:val+=e*score[('shore',)+ky]
    assert val>=0,(v,B,val);kept+=1
 return kept,gap
if __name__=='__main__':
 P=json.loads(gzip.decompress(base64.b64decode(b''.join(p.read_bytes()for p in sorted(here.glob('prices-*.b64'))),validate=True)))
 check_switching();num=counts=0;gap=None
 for high in (False,True):
  for j in (1,2,3):
   n,rs=members(j,high)
   for k,c in enumerate(rs):
    key=('high-'if high else '')+f'{j}-{k}'
    if high and j==1 and k in (1,3,4,5):
     print('retained in this first stage',key);continue
    ncol,g=verify(n,c,high,P.pop(key));num+=1;counts+=ncol;gap=g if gap is None else min(gap,g)
    print(key,ncol,g,flush=True)
 assert num==128 and not P
 print('PASS',num,'representatives; columns',counts,'minimum strict RHS gap',gap)
