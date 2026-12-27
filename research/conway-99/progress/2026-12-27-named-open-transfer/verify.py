"""Exact fixture checks on SRG(9,4,1,2); theorem is proved algebraically in README.md."""
from itertools import combinations,permutations
from collections import Counter
V=set(range(9))
A={x:{y for y in V if y!=x and (x//3==y//3 or x%3==y%3)} for x in V}
def involutions(xs):
 if not xs:yield {};return
 a,*left=xs
 for d in involutions(left):yield {a:a,**d}
 for k,b in enumerate(left):
  for d in involutions(left[:k]+left[k+1:]):yield {a:b,b:a,**d}
def orbits(S,f):
 return [{a,f[a]} for a in sorted(S) if a<=f[a]]
def subsets(xs):
 return (s for k in range(len(xs)+1) for s in combinations(xs,k))
def bins(X,Y,z):
 Q=Counter()
 for i,j in combinations(sorted(A[z]&Y),2):
  if j in A[i] or len(A[i]&A[j]&Y)!=1:continue
  Q[tuple(sorted({i,j}-X))]+=1
 return Q
def im(f,s):return {f[i]for i in s}
def tests():
 stats=Counter()
 for X0 in (s for n in range(2,7)for s in combinations(range(9),n)):
  X=set(X0);O=V-X
  for f in involutions(sorted(O)):
   if all(f[a]==a for a in O) or any(im(f,A[a]&O)!=A[f[a]]&O for a in O):continue
   stats['ordinary maps']+=1
   for selected in subsets(orbits(O,f)):
    Z=set().union(*selected); W=O-Z;Y=X|Z
    if not W:continue
    bins0={z:bins(X,Y,z)for z in W}
    for z,B in bins0.items():assert Counter({tuple(sorted(im(f,s))):v for s,v in B.items()})==bins0[f[z]]
    opened=sum(sum(k.values())for k in bins0.values())
    for p in X:
     C=A[p]&O;F=im(f,C);C0=C-Z
     avail={z for z in W-C0 if not(A[z]&C0)}
     zbase=avail|im(f,avail)
     bonus={z for z in avail&im(f,avail) if A[z]&((C^F)&Z)}
     assert opened>=len(zbase)+len(bonus)
     stats['partial-star alternatives']+=1
     if not C0:
      assert zbase==W and bonus=={z for z in W if A[z]&(C^F)}
      stats['full stars']+=1
      if bonus:stats['strict improvements']+=1
     if bonus:stats['positive gains']+=1
 print(dict(stats))
 assert stats['strict improvements'] and stats['positive gains']>stats['strict improvements']

def small_e(root):
 from pathlib import Path
 src=(Path(root)/'verify.py').read_text().split("if __name__=='__main__':")[0]
 old='for e in range(n*(27+n)//18+1):'
 assert src.count(old)==1
 S={};exec(src.replace(old,'for e in edge_list:'),S)
 out=Counter()
 for e in range(110,117):
  S['edge_list']=[e]
  for T in range(3,min(16,e-106)):
   for ee,M,c,r in S['both'](36,7,T,32):
    if S['walkcut'](36,7,e,T,M,c):
     R=r-3*T;out[e,T]=max(out.get((e,T),-1),R)
 assert out=={(116,3):10}
 print('up to 116 exact maximum open counts',dict(out))
 for k,target in [(2,226),(3,236),(4,240)]:
  beta=4-k;n=40+k
  assert 99-n+29*k-3*k*k+3*beta+117==target
 print('R(Y)+e(Y) floors by k=2,3,4: 226,236,240')

if __name__=='__main__':
 import sys
 tests();small_e(sys.argv[1])
