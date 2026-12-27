"""Exact rational smoke test of the general real lift on Petersen restrictions."""
from fractions import Fraction as R
from itertools import combinations,permutations
from collections import Counter
def tr(M):return list(map(list,zip(*M)))
def mm(A,B):return [[sum(x*y for x,y in zip(a,b)) for b in tr(B)]for a in A]
def eye(n):return [[int(i==j)for j in range(n)]for i in range(n)]
def run():
 pts=list(combinations(range(5),2));nv=len(pts);A=[[int(len(set(a)&set(b))==0)for b in pts]for a in pts]
 aut=[tuple(pts.index(tuple(sorted((f[i],f[j]))))for i,j in pts)for f in permutations(range(5))]
 results=Counter()
 for z in (3,4,5):
  seen=set()
  for O in combinations(range(nv),z):
   if O in seen:continue
   seen.update(tuple(sorted(g[i]for i in O))for g in aut);X=sorted(set(range(nv))-set(O));n=len(X)
   L=[[A[x][y]for y in X]for x in X];B=[[A[i][x]for x in X]for i in O]
   for f in permutations(range(z)):
    if f==tuple(range(z))or any(A[i][j]!=A[O[f[k]]][O[f[l]]]for k,i in enumerate(O)for l,j in enumerate(O)):continue
    us=[];vs=[];ds=[]
    for a,b in zip([[1]*n]+B,[[1]*n]+[B[f[i]]for i in range(z)]):
     u=list(map(R,a));v=list(map(R,b))
     for x,y,d in zip(us,vs,ds):
      ca=sum(p*q for p,q in zip(u,x))/d;cb=sum(p*q for p,q in zip(v,y))/d;assert ca==cb
      u=[p-ca*q for p,q in zip(u,x)];v=[p-cb*q for p,q in zip(v,y)]
     d=sum(q*q for q in u);assert d==sum(q*q for q in v)
     if d:us.append(u);vs.append(v);ds.append(d)
    Q=[[int(i==j)+sum((v[i]-u[i])*u[j]/d for u,v,d in zip(us,vs,ds))for j in range(n)]for i in range(n)]
    assert mm(tr(Q),Q)==eye(n) and mm(L,Q)==mm(Q,L) and all(sum(r)==1 for r in Q)
    assert mm(Q,tr(B))==tr([B[f[i]]for i in range(z)])
    results['tested']+=1
    if not any(all(g[x]==O[f[a]]for a,x in enumerate(O))for g in aut):
     results['nonextending']+=1;assert any(any(t not in (0,1)for t in row)for row in Q)
  print('through ordinary size',z,dict(results))
 assert results['nonextending'] and results['tested']>results['nonextending']
 print('PASS: canonical Gram lift, exact on all listed Petersen restrictions')
if __name__=='__main__':run()
