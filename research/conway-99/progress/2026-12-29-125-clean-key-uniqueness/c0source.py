from sym import *
from itertools import product,permutations,combinations_with_replacement,combinations
from collections import Counter
from functools import lru_cache
def matchX(e):
 # canonical H-H edge: both matching caps, or a pair of opposite cross caps.
 return [()] if e==1 else [((0,1),),((2,4),)]
def mothers(E,ed):
 hh=0 if E else 1;BP=6-E
 # private label order flexible; quotient on eventual interested homogeneous H signatures, not all combined.
 group=list(hperms());can=lambda pp,g:tuple(sorted(perm(m,g)for m in pp))
 G=[z for _,z in group if tuple(sorted(tuple(sorted((z[i],z[j])))for i,j in ed))==ed]
 C=sorted(m for m in range(1,1024)if m.bit_count()<=2);sets=set()
 for P in combinations(C,3):
  if sum(m.bit_count()for m in P)!=BP or P[0]&P[1] or P[0]&P[2] or P[1]&P[2]:continue
  if any((m>>(2*i)&3)==3 for m in P for i in range(1,5)):continue
  if not all(any(m>>u&1 for m in P)and any(m>>v&1 for m in P) and not any(m>>u&1 and m>>v&1 for m in P)for u,v in ed):continue
  sets.add(P)
 for P in sorted(sets):
  if P not in sets:continue
  O={can(P,z)for z in G};assert min(O)==P;sets-=O
  pH=[next((j for j,m in enumerate(P)if m>>i&1),-1)for i in range(10)]
  for exc in [-1] if E==0 else range(4):
   # unique positive p with a single H sees one extra B-neighbor outside this first mother,
   # and that station is rooted at x=exc. At E1 this B vertex is named later.
   mate=next((j for j,m in enumerate(P)if m.bit_count()==1),-1)
   gP=[]
   for x in range(4):
    deg=tuple(2-sum((m>>i&1)*(E0[i]>>x&1)for i in range(10))-int(j==mate and x==exc)for j,m in enumerate(P))
    pairs=[]
    for l,r in combinations_with_replacement((1,2,4,3,5,6),2):
     if tuple((l>>j&1)+(r>>j&1) for j in range(3))==deg:pairs.append((l,r))
    gP.append(pairs)
   for z in product(*gP):
    L=sum((tuple(sorted(w))for w in z),())
    em={i for ei in ed for i in ei}
    H=[i for i,h in enumerate(pH)if h>=0 and i not in em]
    dual=[a for a,u in enumerate(L)if u.bit_count()==2]
    if len(dual)!=len(H):continue
    order=sorted(dual,key=lambda i:sum(not(E0[h]>>(i//2)&1)and not (L[i]>>pH[h]&1)for h in H))
    pos=[tuple(h for h in H if not(E0[h]>>(i//2)&1)and not (L[i]>>pH[h]&1))for i in order]
    if not all(pos):continue
    # For positive-positive pairs just the named signed subgraph must not exceed codegree2.
    if any(sum((k>>i&1)*(k>>j&1)for k in L)>2 for i,j in combinations(range(3),2)):continue
    def assign(k,tr,used):
     if k==len(order):yield tuple(tr.get(i,-1) for i in range(8));return
     for h in pos[k]:
      if h in used:continue
      tr[order[k]]=h;yield from assign(k+1,tr,used|{h})
    for dest in assign(0,{},set()):
     # actual vertex order: 0..3 X, 4..13 H, 14..16 three private P, 17..24 B1 negatives L.
     a=[0]*25
     def add(i,j):a[i]|=1<<j;a[j]|=1<<i
     add(0,1);add(2,3)
     for h in range(10):
      for k in ids(E0[h]):add(4+h,k)
      if pH[h]>=0:add(4+h,14+pH[h])
     for u,v in ed:add(4+u,4+v)
     for i in range(8):
      add(17+i,i//2)
      for p in ids(L[i]):add(17+i,14+p)
      if dest[i]>=0:add(17+i,4+dest[i])
     if any((a[i]&a[j]).bit_count()>2-int(a[i]>>j&1)for i,j in combinations(range(25),2)):continue
     yield P,exc,L,dest,tuple(a)
if __name__=='__main__':
 import sys
 for E in map(int,sys.argv[1:]):
  for ed in matchX(E):
   h='none' if not ed else 'cap'if ed[0][0]==0 else 'cross';cc=Counter()
   with open('mother-%d-%s.txt'%(E,h),'w')as out:
    for P,exc,L,d,a in mothers(E,ed):
     print(*P,exc,*L,*d,file=out);cc[P]+=1
   print(E,ed,'physical 25 boards',sum(cc.values()),'P profiles',len(cc),flush=True)
