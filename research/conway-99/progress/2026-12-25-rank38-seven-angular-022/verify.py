"""No imports outside the Python standard library. All moments and prices are integers."""
from math import comb,gcd
from functools import reduce
from itertools import permutations,combinations_with_replacement
import json,base64,zlib
from pathlib import Path
ps=(-6,1,8);ts=list(combinations_with_replacement(ps,3));den=10**23
def blank():return [0]*15
def local(pos,v):w=blank();w[pos]=v;return w
def kernel(r,s,t):
 z=22*t-r*s
 return 45*z**3-3*z*(484-r*r)*(484-s*s)
def cmoment():
 w=blank();v={-6:1,1:0,8:-1}
 for j,t in enumerate(ts):
  w[3+j]=sum(v[r]*v[s]*kernel(r,s,u)for r,s,u in permutations(t))
 for i,p in enumerate(ps):w[i]=2*v[p]**2*kernel(p,p,22)
 d=reduce(gcd,w);return [k//d for k in w]
cub=cmoment()
assert cub==[458752,0,378000,-40896,1009,-280,0,2925,-120720,0,0,2295,1440,0,0]
ix=3+ts.index((-6,8,8))
def named(id,m,S,U):
 w=blank()
 if id=='gram':w[:3]=[2*p for p in ps];w[-1]=22*m
 elif id=='res':w[2]=1;w[13]=-1
 elif id=='ex':w[2]=-1;w[13]=1;w[-1]=S*(3*m//2)
 elif id=='inverse':w[0]=20+6*S;w[ix]=-1
 elif id[0]=='rect':
  k=id[1];assert isinstance(k,int)and k>=0
  w[ix]=1;w[13]=-2*k;w[-1]=U*k*(k+1)
 elif id[0]=='proj':
  assert id==['proj',3,[1,0,-1]];w=cub.copy()
 elif id[0]=='eq':
  _,j,sg=id;assert sg in (-1,1)and j in range(4)
  if j==0:w[:3]=[1,1,1];w[-1]=-comb(m,2)
  else:w[j-1]=2-m;w[3:13]=[t.count(ps[j-1])for t in ts]
  w=[k*sg for k in w]
 else:raise ValueError(id)
 return w
def solve(S,U,n,B,joint):
 stock=[0,0];part=[0,0];active=set()
 for m in range(2,n+1):
  acc=local(13,den);key=str((S,m))
  for id,mul in joint.pop(key):
   assert isinstance(mul,int)and mul>0
   w=named(id,m,S,U);acc=[a+mul*b for a,b in zip(acc,w)]
   active.add(id if isinstance(id,str)else id[0])
  c2=comb(m,2);c3=comb(m,3);caps=[c2]*3+[c3]*10+[c2]
  stock.append((acc[-1]+sum(max(0,a)*b for a,b in zip(acc,caps)))//den)
  part.append(max(stock[k]+part[m-k]for k in range(1,m+1)))
 F=max(part);K=4*F//3
 # A bucket of s signing lines contributes at most 6s endpoints when at most three root-pairs.
 out=[]
 for lo in (3,4,5,6,7,8):
  dp=[0]
  for q in range(1,K+1):
   dp.append(max([dp[-1]]+[dp[q-comb(s,3)]+6*s for s in range(lo,9)if comb(s,3)<=q]))
  out.append((dp[-1],max(0,B-dp[-1])))
 print('S',S,'raysizes',n-1,'active',sorted(active),'F',F,'triangles',K,'incidences/absences s>=3..8',out)
 return F,K,out
def main():
 j=json.loads(zlib.decompress(base64.b64decode(Path(__file__).with_name('receipts.b64').read_bytes())))
 a=solve(0,466,337,96326,j);b=solve(1,452,227,96968,j)
 assert a[:2]==(10470,13960) and b[:2]==(6981,9308) and not j
 assert a[2][1][1]==12566 and b[2][1][1]==41120
 print('PASS both integer angular ledgers and the one shared all-support signing budget.')
if __name__=='__main__':main()
