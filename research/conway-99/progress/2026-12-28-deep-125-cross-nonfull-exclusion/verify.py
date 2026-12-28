"""All 144 relative six-neighbor sign ledgers and all 209 wing submatchings."""
from itertools import product, combinations, permutations
from collections import Counter
P=range(99); Q=range(4); E=(8,9)
L=[list(range(11+10*r,21+10*r)) for r in Q]
B=[list(range(51+4*r,55+4*r)) for r in range(2)]
adj={r:{(r-1)%4,(r+1)%4,4+r,4+(r-1)%4}|set(L[r]) for r in Q}
adj.update({8+i:{9-i,10}|set(B[i])|{L[r][2*i+j] for r in Q for j in range(2)} for i in range(2)})
assert all(len(x)==14 for x in adj.values())
d={r:tuple(3*(r==u)-int(u in adj[r]) for u in P) for r in adj}
def signs(b,choice,blind):
    pc={0,3} if b else {0,1}; nc=set(Q)-pc; cp,cn=(7,5) if b else (4,6)
    pos={8,9,cn}|pc|{L[r][choice[r]] for r in nc}
    neg={10,cp}|nc|{i for r in pc for i in L[r][:4]}|{L[r][choice[r]] for r in pc}|set(blind[0]+blind[1])
    assert len(pos)==7 and len(neg)==18 and not pos&neg
    return [int(v in pos)-int(v in neg) for v in P]
def norm(s):return sum(x*x for x in s)
def edged(s):return any(s[r] and any(s[u]==s[r] for u in adj[r]) for r in adj)
mates=[tuple(zip(i,j)) for n in range(5) for i in combinations(B[0],n) for j in permutations(B[1],n)]
assert len(mates)==209
# No solver, hidden topology, relabelled-case presumption or all-graph search.
hist=Counter();last=[]
for w,l,r in product(range(16),range(3),range(3)):
 a=signs(0,[4]*4,[x[:2] for x in B]); b=signs(1,[4+((w>>q)&1) for q in Q],[x[:n]+x[2:4-n] for x,n in zip(B,(l,r))])
 de=[d[8][i]+d[9][i] for i in P]
 g=[a[i]-b[i]-d[1][i]+d[3][i] for i in P]
 h=[a[i]+b[i]-de[i]-d[0][i]+d[2][i] for i in P]
 g,h=sorted((g,h),key=norm);ws=(a,[de[i]-a[i] for i in P],b,[de[i]-b[i] for i in P])
 n=norm(g);assert n+norm(h)==36 and all(x*y==0 for x,y in zip(g,h))
 for M in mates:
  if len(M)==4:continue
  hist['all']+=1
  if n<14 or edged(g) or any(g[i] and g[i]==g[j] for i,j in M):continue
  js=[tuple(e for e in M if z[e[0]]==z[e[1]]==-1) for z in ws]
  if any(len(j)!=1 for j in js):continue
  reps=sorted(e[0] for e,m in Counter(js).items() if m>=2);assert reps
  assert all(h[i] and h[i]==h[j] for i,j in reps)
  if n==18:continue # other 018 independent, cannot have this repeated rung
  if n==14:
   if any(not g[q] and sum(g[i]==1 for i in adj[q])>1 for q in adj):continue
   must={(i,j) for i in B[0] for j in B[1] if g[i]*g[j]==-1}
   assert len(must)==2 and not must.issubset(set(M)) # Fano-complement K2,2 geometry
   continue
  assert n==16
  hist['016+020 after short-shore/receipt tests']+=1
  J=reps[0];s=[x*h[J[0]] for x in h]
  def known(i,j):
   if i in adj:return int(j in adj[i])
   if j in adj:return int(i in adj[j])
   if i in B[0] and j in B[1]:return int((i,j) in M)
   if j in B[0] and i in B[1]:return int((j,i) in M)
   return -1
  edges={sign:[(i,j) for i,j in combinations(P,2) if s[i]==s[j]==sign and known(i,j)==1] for sign in (-1,1)}
  if any(len(e)>1 for e in edges.values()):continue # 020 shore edge bound
  hist['at most one known edge per 020 shore']+=1
  if any(sum(s[i]==-1 for i in bi)>1 for bi in B):continue # unique cap of E_end--J_end
  pos=[i for i in Q if s[i]==1];neg=[i for i in Q if s[i]==-1]
  assert len(pos)==len(neg)==1;p,t=pos[0],neg[0]
  assert known(p,t)==0 and edges[1]==[J]
  out=[z for z in P if s[z]==-1 and known(t,z)==1 and known(p,z)==0]
  assert len(out)==1;z=out[0]
  tv=[(v,q) for v in P for q in Q if v not in (t,z) and s[v]==-1 and known(v,p)==0 and s[q]==0 and known(v,q)==known(t,q)==1]
  assert tv
  hist['zero commoner contradiction']+=1
  last.append((w,l,r,tuple(M),p,t,z,*tv[0]))
# On each of these final eight, C=Ppos minus {p} and N(t): size four. z sees
# all four, v sees at least three. Real codegree of the distinct z,v is <=two.
assert hist=={'all':26640,'016+020 after short-shore/receipt tests':76,'at most one known edge per 020 shore':56,'zero commoner contradiction':8},hist
assert Counter(w for w,*_ in last)=={7:2,11:2,13:2,14:2}
assert all(len({p,t,z,v,q})==5 for *_,p,t,z,v,q in last)
print('PASS',hist)
for row in last:print(row)
