from pathlib import Path
transcript=Path(__file__).with_name("VERIFICATION.txt").read_text()

from itertools import combinations, permutations, product
from collections import Counter
mul=((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
S=[[sum((mul[a][(x>>i)&3])<<i for i in range(0,12,2)) for x in range(4096)] for a in range(4)]
r=[min(S[1][x],S[2][x],S[3][x]) for x in range(4096)]
assert len(set(r))==1366
F=(1,4,16,64,85,256)
H=[tuple(map(int,s.split("reps ")[1].split()))for s in transcript.splitlines() if s.startswith('CHART')]
def literal(P):
 E=[S[j][v] for v in P for j in (1,2,3)]
 sums={x^y for x,y in combinations(E,2)}
 assert 0 not in sums and len(sums)*2==len(E)*(len(E)-1)
 return sum(1<<r[x] for x in sums if r[x]==x)
literal(tuple(map(int,transcript.split('columns ')[1].splitlines()[0].split())))
def census():
 cand=range(257,512); L={}
 for x in cand:
  if (D>>x)&1:continue
  ns=[r[x^S[a][p]] for p in F for a in range(1,4)]
  if len(set(ns))<18 or D&sum(1<<i for i in ns): continue
  L[x]=(1<<x)+sum(1<<i for i in ns)
 void={}
 for x,y in combinations(L,2):
  void[x,y]=sum(1<<r[x^S[a][y]] for a in range(1,4))
 def go(E,C,U):
  if len(E)>=9:
   assert len(E)<=11
   A.add(E)
  for j,(x,m) in enumerate(C):
   T=U|m;P=[]
   for y,n in C[j+1:]:
    if n&m:continue
    e=void[x,y]
    if not e&(n|T):P.append((y,n|e))
   go(E+(x,),P,T)
 A=set();go(F,list(L.items()),D)
 return A
D=literal(F)
A=census()
print("marked",Counter(map(len,A)),flush=True)
P=list(permutations(F[:5]))
auto={}
def basis_map(B):
 P=[0]
 for b in B:
  P=[x^S[a][b]for a in range(4) for x in P]
 return {x:i for i,x in enumerate(P)}
def linear(B,x):
 z=0
 for i in range(len(B)):z^=S[(x>>(2*i))&3][B[i]]
 return z
T=[[(v&0x555)^((v&0xaaa)>>1)^(v&0xaaa) if j else v for v in range(1024)]for j in range(2)]
def check(h,index):
 U=set();Z=[]
 for B in combinations(h,5):
  c=basis_map(B[:4]).get(B[4])
  if c is None:continue
  assert all((c>>j)&3 for j in (0,2,4,6))
  v=[S[c>>(2*k)&3][x]for k,x in enumerate(B[:4])]
  for w in h:
   if w in B:continue
   D=basis_map(v+[w]);assert len(D)==1024
   rem=[D[x] for x in h if x not in B and x!=w]
   for p in P:
    vals=[linear(p[:4],x) for x in rem]
    for b in range(1,4):
     zs=[r[u^S[b][x&768]] for u,x in zip(vals,rem)]
     for j in range(2):
      W=F+tuple(sorted(T[j][x]for x in zs))
      U.add(W)
      if W==h:
       basis=(*p[:4],S[b][256])
       Z.append([T[j][linear(basis,D[x])] for x in range(1024)])
 assert U.issubset(A)
 A.difference_update(U)
 occ=literal(h)
 V={i for i in range(1,1024) if i==r[i] and not (occ>>i)&1}
 groups=sorted({tuple(sorted({r[z[i]] for z in Z}))for i in V},key=lambda u:(-len(u),u))
 assert sum(map(len,groups))==len(V) and set().union(*groups)==V
 for g in groups:
  for i in g:assert {r[z[i]] for z in Z}==set(g)
 auto[index]=groups
 print("chart",index,"marked",len(U),"automaps",len(Z),"dirs",len(groups),flush=True)
for i,h in enumerate(H):check(h,i)
assert not A

def outside(k):
 h=H[k];m=len(h);groups=auto[k]
 rank={a:j for j,g in enumerate(groups)for a in g}
 pool=[x|1024 for x in range(1,1024) if r[x] in rank]
 # All actual rays packed directly as normalized vectors: secant labels via x+a*y.
 base=literal(h+(1024,))
 def sec(x,y):return sum(1<<r[x^S[j][y]] for j in range(1,4))
 raw=[(x,(1<<x)+sum(sec(x,t)for t in h+(1024,)))for x in pool]
 for x,q in raw:assert q.bit_count()==3*(m+1)+1 and not q&base
 counts=[0]*23
 def fold(x,P,T):
  out=[]
  for y,n in P:
   if n&T or rank.get(r[x^y],-1)<f:continue
   e=sec(x,y)
   if not e&(T|n):out.append((y,n|e))
  return out
 def go(depth,C,U):
  counts[depth]+=1
  assert m+depth<22
  need=22-depth-m
  for j in range(len(C)-need+1):
   x,q=C[j]
   go(depth+1,fold(x,C[j+1:],U|q),U|q)
 for f,g in enumerate(groups):
  t=1024+g[0]
  P=[(x,n)for x,n in raw if rank[r[x^1024]]>=f and x!=t]
  U=base|dict(raw)[t]
  go(2,fold(t,P,U),U)
 print("literal replay",k,counts[2:23-m])
outside(3)
