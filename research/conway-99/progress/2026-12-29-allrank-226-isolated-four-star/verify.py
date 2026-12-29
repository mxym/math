from itertools import combinations,permutations
from collections import Counter
def board(m,ma):
 A=[0]*28
 def ed(i,j):
  assert i!=j and not(A[i]>>j&1);A[i]|=1<<j;A[j]|=1<<i
 for i,j,l in ((0,2,4),(0,3,5),(1,2,6),(1,3,7)):
  ed(i,j);ed(i,l);ed(j,l)
 ed(0,8);ed(1,9);ed(8,7);ed(9,5)
 for k in range(4):
  ed(0,10+k);ed(1,14+k);ed(3,18+k)
  if k>=2*m:ed(10+k,14+k)
 for i in range(m):ed(10+2*i,11+2*i);ed(14+2*i,15+2*i)
 for i in (0,ma,22,23,24,25):ed(i,27)
 return A
def st(m,ma):
 A=board(m,ma);G=(1<<28)-1;pos={0,1};neg=set(range(27))-pos-{3};U=27
 forb=[(1<<i)|(1<<j) for i,j in combinations(range(28),2) if (A[i]&A[j]).bit_count()==2-(A[i]>>j&1)]
 R=Counter();witness={}
 for j in (1,3):
  for c in (0,1):
   if j==1 and c:continue
   v=(1<<j)|(1<<27)|(c<<0)
   for N in combinations(sorted(neg-{26}),4+int(j==1)+c):
    x=v|sum(1<<i for i in N);R[j,'all']+=1
    if any(x&f==f for f in forb):continue
    if any((a&x).bit_count()+(x>>i&1)>2 for i,a in enumerate(A)):continue
    R[j,'surv']+=1;witness[j]=N
 assert not witness
 print('internal matching / mate',m,ma,'bad prospective witnesses',len(witness))
for m in range(3):
 for ma in [8]+([10+2*m] if m!=2 else []):st(m,ma)

U=range(5);E=tuple(combinations(U,2));n=0;classes=set()
for es in combinations(E,5):
 d=[sum(i in e for e in es)for i in U]
 if min(d)<1 or max(d)>3:continue
 n+=1
 classes.add(min(tuple(sorted(tuple(sorted((p[i],p[j])))for i,j in es))for p in permutations(U)))
assert len(classes)==4
for case,cap,need in ((1,(1,1,1,1),5),(3,(0,1,1,1),4)):
 assert sum(cap)<need
assert sum((2,1))>2
print("root-label graphs",n,len(classes),"PASS")
