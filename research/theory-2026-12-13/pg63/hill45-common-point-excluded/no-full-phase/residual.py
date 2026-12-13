"""Standalone short follow-up to 651c016b, not using any phase45 output."""
from check import *
from itertools import combinations,product
assert __debug__
def run():
 assert sorted((a,b,10-a-b) for a in range(11) for b in range(11-a) if 9*a+3*b==63)==[(6,3,1),(7,0,3)]
 for L in orbits():
  entries=json.loads(Path(str(L)+'.json').read_text())
  rows=[z for z in entries if z[2]=='no46']
  P,E,aff,R=getrows(L)
  assert len(rows)==len(set(z[0]for z in rows))==11 and len(P)==77
  gate=geom(L)
  count=0
  for idx,s,tag,H,Z,fail,dpass in rows:
   coef=[idx//3**(15-i)%3 for i in range(16)]
   rho=list(map(int,s))
   assert len(rho)==77 and all((t+dot(col,coef))%3==a for col,t,a in zip(zip(*R),aff,rho))
   assert set(s)==set('02') and not(H or fail or dpass)
   assert Z==[i for i in range(66,77) if rho[i]==2] and len(Z)==1
   table,ok=gate[Z[0]]
   assert tuple((b+8-sum(rho[i]for i in c))%3 for p,c,b in table)not in ok
   U=[p for p,t in zip(P,rho) if t==2]
   extra=[P[i]for i in range(66,77)if rho[i]==0]
   assert len(U)==13 and len(extra)==10
   assert len(set(U+extra))==23 and rk(U)==3
   assert all(norm(add(p,q,s))in U for p,q in combinations(U,2)for s in [1,-1])
   B=[odd[p]for p in U]
   assert len(M)==35 and rk(B)==10
   assert all(sum(p[j]*u[k]for p,u in zip(U,B))%3==0 for j in range(5)for k in range(35))
   n=0
   for w in combinations(extra,3):
    assert rk(B+[odd[p]for p in w])==13
    n+=1
   assert n==120
   count+=n
   print('PLANE',L,idx,Z[0],','.join(''.join(map(str,p))for p in U),'rank 3 odd 10 triples',n,'odd 13')
  print('END',L,len(rows),count)
 # Check every number of exceptional e=9 positions at the origin.
 vals=[8-2*13+3*7-9*k for k in range(8)]
 assert all(v%9==3 for v in vals)
 print('N(0)',vals,'PASS')
if __name__=='__main__':run()
