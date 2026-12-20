"""Test the rank-38 cross-root Gram obstruction from established ordinary graph records.
Input JSON: {"grids":[[9 distinct IDs],...],"components":[{"W":[36 IDs],"C":[component IDs]},...]}.
This does not prove the input records are true grids/components; it never assumes missing edges are nonedges.
Run with --self-test to exercise the finite-field rank and determinant checks.
"""
import json,sys
from collections import Counter
def spectrum(G):
 a=[list(map(lambda x:x%7,r))for r in G];n=len(a);r=0;d=1
 assert all(len(v)==n for v in a) and all(a[i][j]==a[j][i] for i in range(n)for j in range(i))
 while a:
  z=next((i for i in range(len(a))if a[i][i]),None)
  if z is None:
   unit=next(((i,j)for i in range(len(a))for j in range(i)if a[i][j]),None)
   if unit is None:break
   z,j=unit
   # Simultaneous row/column addition gives a nonzero diagonal and changes determinant by a square.
   for k in range(len(a)):a[z][k]=(a[z][k]+a[j][k])%7
   for k in range(len(a)):a[k][z]=(a[k][z]+a[k][j])%7
  p=a[z][z];r+=1;d=d*p%7;ix=[i for i in range(len(a))if i!=z]
  a=[[(a[i][j]-a[i][z]*pow(p,-1,7)*a[z][j])%7 for j in ix]for i in ix]
 return r,d
def status(G):
 r,d=spectrum(G);return r,d,'EXCLUDED' if r>16 or (r==16 and d not in (1,2,4)) else 'not excluded by this test'
def ids(v,n):
 assert len(v)==n and len(set(v))==n and all(isinstance(x,int)and 0<=x<99 for x in v)
 return set(v)
def check(o):
 V=[]
 for spec in o.get('grids',[]):
  g=ids(spec,9);V.append([(int(i in g)-pow(11,-1,7))%7 for i in range(99)])
 for block in o.get('components',[]):
  W=ids(block['W'],36);C=ids(block['C'],len(block['C']));assert len(C)in(6,12,18,24,30,36)and C<=W
  V.append([(int(i in C)-len(C)*pow(36,-1,7)*int(i in W))%7 for i in range(99)])
 return status([[sum(x*y for x,y in zip(a,b))%7 for b in V]for a in V])
if __name__=='__main__':
 if sys.argv[1:] == ['--self-test']:
  def diag(d):return [[a if i==j else 0 for j in range(len(d))]for i,a in enumerate(d)]
  assert status(diag([1]*15+[0]))==(15,1,'not excluded by this test')
  assert status(diag([1]*15+[3]))==(16,3,'EXCLUDED')
  assert status(diag([1]*16))==(16,1,'not excluded by this test')
  assert status(diag([1]*17))==(17,1,'EXCLUDED')
  assert spectrum([[0,1],[1,0]])[0]==2 and spectrum([[0,1],[1,0]])[1] not in (1,2,4)
  t=check({'grids':[list(range(9))]*3});assert t[0]==1 and t[1] in (3,5,6)
  print('six checks passed')
 else:
  with open(sys.argv[1],encoding='utf-8') as f:z=check(json.load(f))
  print('Gram rank',z[0],'nonzero determinant representative',z[1],z[2])
