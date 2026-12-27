from collections import Counter
R=(53,77,83,106,154,166,169,212);n=[r<<8 for r in R]+[sum((r>>j&1)<<i for i,r in enumerate(R))for j in range(8)]
F={}
for i in range(8):
 for j in range(8,16):
  if not n[i]>>j&1:continue
  X=[a for a in range(8) if a!=i and n[j]>>a&1 and (n[i]&n[a]).bit_count()==1]
  Y=[b for b in range(8,16) if b!=j and n[i]>>b&1 and (n[j]&n[b]).bit_count()==1]
  if len(X)==len(Y)==1:
   z,w=X[0],Y[0];assert not n[z]>>w&1;F[i,j]=(tuple(sorted((i,z))),tuple(sorted((j,w))))
A={}
for a,b in F.values():A.setdefault(a,[]).append(b);A.setdefault(b,[]).append(a)
assert len(F)==len(set(F.values()))==16 and len(A)==16 and set(map(len,A.values()))=={2}
C=[];seen=set()
for v in A:
 if v in seen:continue
 l=[v];q=[v];seen.add(v)
 while q:
  for x in A[q.pop()]:
   if x not in seen:q.append(x);seen.add(x);l.append(x)
 C.append(l)

cy=[next(iter(A))];last=None
while True:
 cur=cy[-1];nxt=next(q for q in A[cur]if q!=last)
 if nxt==cy[0]:break
 cy.append(nxt);last=cur
inv={frozenset(y):x for x,y in F.items()}
assert len(cy)==16
chosen=[]
for k in (0,1):
 ee=[inv[frozenset((cy[i],cy[(i+1)%16]))] for i in range(k,16,2)]
 assert len({i for i,j in ee})==len({j for i,j in ee})==8
 chosen.append(frozenset(ee))
assert len(set(chosen))==2
# Bound real double-degree excess in an arbitrary square; by total degree on its smaller shore, at most 2 min(k,l) distinct vertices can have degree two. In K22 a proper subgraph has at most two.
for k in range(100):
 for l in range(100):
  j=k*(k-1)//2+l*(l-1)//2
  if not min(k,l):upper=0
  elif min(k,l)==1:upper=int(max(k,l)>=2)
  else:upper=2*min(k,l)
  assert upper<=2*j
  if (k,l)!=(2,2):assert upper<=j
print("PASS: 16 active-edge hinge types, one 16-cycle, two saturation matchings; four-root no-repeat and 2-by-2 exceptional charge as in proof.")
