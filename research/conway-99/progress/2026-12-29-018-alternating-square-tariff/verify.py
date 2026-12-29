"""Exact arithmetic. Requires a Node binary; the core generator is the adjacent physical catalogue."""
import itertools as it,sys,json,subprocess,tempfile
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from math import ceil,comb
HERE=Path(__file__).resolve().parent
pc=int.bit_count
def cores():
 path=Path(sys.argv[1])if len(sys.argv)>1 else HERE.parent/'2026-12-29-real018-127-debit'/'catalog.cjs'
 if not path.is_file():
  hits=list(HERE.parent.glob('*/catalog.cjs'))
  import hashlib
  hits=[p for p in hits if hashlib.sha256(p.read_bytes()).hexdigest()=='9fdea8ed07cecef1b64c2cce886625e423f783dd08f1575dd503c5bd9422921a']
  assert hits,'pass the path to catalog.cjs from b77b4933';path=hits[0]
 import hashlib
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='9fdea8ed07cecef1b64c2cce886625e423f783dd08f1575dd503c5bd9422921a'
 with tempfile.TemporaryDirectory()as td:
  q=subprocess.run(['node',str(path.resolve())],cwd=td,stdout=subprocess.PIPE,check=True)
  return json.loads((Path(td)/'core18.json').read_text())
def small(n):
 ans=Counter();rkey=set()
 for a in range(n//2+1):
  b=n-a
  for tup in it.combinations_with_replacement(range(1<<b),a):
   if any(pc(x&y)>2 for x,y in it.combinations(tup,2)):continue
   col=[sum((x>>j&1)<<i for i,x in enumerate(tup))for j in range(b)]
   if any(pc(x&y)>2 for x,y in it.combinations(col,2)):continue
   sq=sum(pc(x&y)==2 for x,y in it.combinations(tup,2))
   ans[sq]+=1
   if n==7 and sq==3:
    assert a==3 and b==4
    assert sorted(pc(x)for x in tup)==[3]*3 and sorted(pc(x)for x in col)==[2,2,2,3]
    deg3=next(i for i,x in enumerate(col)if pc(x)==3)
    assert sorted(x for j,x in enumerate(col)if j!=deg3)==[3,5,6]
    rkey.add((a,b))
 return max(ans),rkey
def tariffs():
 z=F(8,5)+F(36,4*51);assert z==F(151,85)
 for hi in (7,8):
  count=0
  for A in range(9):
   for b in range(7):
    for a in range(7-b):
     t=4+A+a-b
     if abs(t) not in {0,1,2,3,4,7,hi}:continue
     if t in (2,3) and b>2 or t>=7 and b:continue
     if t==4 and b not in (0,2):continue
     C=A+a-F(b,2)
     assert C<=({7:3,8:4}.get(t,0)+int(t==4 and b==2))
     count+=1
  print('tip and blind tests',hi,count)
def main():
 assert [small(n)[0]for n in (6,7,8)]==[2,3,6];assert small(7)[1]=={(3,4)}
 print('max common induced squares on six, seven, eight aligned sites: 2,3,6; triple on seven has unique 3-by-4 type')
 counts=[]
 for C in cores():
  A=[m<<9 for m in C]+[sum((x>>i&1)<<j for j,x in enumerate(C))for i in range(9)]
  c=sum(pc(x&y)==2 for x,y in it.combinations(C,2));s=k=0
  for o in range(18):
   for P in it.combinations([i for i in range(18)if A[o]>>i&1],3):
    Q=[(A[i]&A[j])^(1<<o)for i,j in it.combinations(P,2)]
    if any(pc(y)!=1 for y in Q)or len(set(Q))!=3:continue
    Q=[y.bit_length()-1 for y in Q];s+=1
    R=[o,*P,*Q]
    # eligible common-neighbour slots on the q side may coincide.
    L=[i for i in range(18)if i not in R and sum(A[i]>>x&1 for x in Q)>=2]
    pays=set(y for i,j in it.combinations(range(3),2)for y in [3*i+j]if any(A[x]>>Q[i]&A[x]>>Q[j]&1 for x in L))
    assert 1<=len(pays)<=3
    k+=len(pays)==1
  assert s+k<=2*c-4 and 3*(s+k)<=14*c-180 and 2*s<=7*c-90
  counts.append((c,s,k))
 assert len(counts)==26
 print('catalogue (squares, signed seven sets, single-payment sets):',counts)
 tariffs()
 assert (99*84//2)//2==2079
 assert F(151,85)*324/2079==F(48924,176715)
 print('W conditional integer a7 at N=2459 using F<=2:',ceil((F(48924,176715)*2459**2-328*2459)/12))
 print('PASS')
if __name__=='__main__':main()
