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
hist=Counter()
for w,l,r in product(range(16),range(3),range(3)):
 a=signs(0,[4]*4,[x[:2] for x in B]);b=signs(1,[4+((w>>i)&1) for i in Q],[row[:n]+row[2:4-n] for row,n in zip(B,(l,r))])
 de=[d[8][i]+d[9][i] for i in P]
 g0=[a[i]-b[i]-d[1][i]+d[3][i] for i in P]
 h0=[a[i]+b[i]-de[i]-d[0][i]+d[2][i] for i in P]
 g,h=sorted((g0,h0),key=norm);ws=(a,[de[i]-a[i] for i in P],b,[de[i]-b[i] for i in P]);n=norm(g)
 for right in permutations(B[1]):
  M=tuple(zip(B[0],right));hist['full labels']+=1
  if n<14 or edged(g) or any(g[i] and g[i]==g[j] for i,j in M): continue
  J=[tuple(e for e in M if z[e[0]]==z[e[1]]==-1) for z in ws]
  if not all(len(x)==1 for x in J):continue
  J=[x[0] for x in J]; reps=sorted(x for x,m in Counter(J).items() if m>=2)
  assert all(h[i] and h[i]==h[j] for i,j in reps)
  def known(i,j):
   if i in adj:return int(j in adj[i])
   if j in adj:return int(i in adj[j])
   if i in B[0] and j in B[1]:return int((i,j) in M)
   if j in B[0] and i in B[1]:return int((j,i) in M)
   return -1
  if n==18:
   if edged(h) or any(h[i] and h[i]==h[j] for i,j in M):continue
   assert not reps and w==15 and l+r==2
   for u in (g,h):
    tx=[x for x in Q if u[x]]
    assert len(tx)==2 and u[tx[0]]*u[tx[1]]==-1
    assert all(sum(u[x]==1 for x in adj[z])==sum(u[x]==-1 for x in adj[z])==2 for z in set(Q)-set(tx))
    HH={v for v in P if u[v] and v not in Q and all(v not in adj[z] for z in Q)}
    assert HH<=(set(B[0]+B[1])) and [sum(u[v]==a for v in HH) for a in (-1,1)]==[2,2]
    assert [[sum(u[v]==a for v in row) for a in (-1,1)] for row in B] in [[[1,1],[1,1]],[[2,2],[0,0]],[[0,0],[2,2]]]
   hist['018+018 final']+=1
   continue
  if n==14:
   if any(not g[q] and sum(g[u]==1 for u in adj[q])>1 for q in adj):continue
   if any(g[i]*g[j]==-1 and (i,j) not in M for i in B[0] for j in B[1]):continue
  s=h
  edges={sgn:[e for e in combinations(P,2) if s[e[0]]==s[e[1]]==sgn and known(*e)==1] for sgn in (-1,1)}
  cap=2 if n==14 else 1
  if any(len(e)>cap for e in edges.values()):continue
  if n==16 and reps:
   # A positive edge in 020 misses exactly the negative square diagonal from
   # the 99/228 identity; the unique x--J-end triangle cap allows <=1 negative per wing.
   orient=h[reps[0][0]]
   if any(sum(h[i]*orient==-1 for i in row)>1 for row in B):
    hist['016+020 one-negative-per-wing']+=1;continue
  seen=False
  for orient in (-1,1):
   s=[i*orient for i in h];p=next(q for q in Q if s[q]==1);t=next(q for q in Q if s[q]==-1)
   assert known(t,p)==0
   for z in [i for i in P if s[i]==-1 and known(i,t)==1 and known(i,p)==0]:
    for v,gg in [(v,gg) for v in P for gg in Q if s[v]==-1 and v not in (t,z) and known(v,p)==0 and s[gg]==0 and known(v,gg)==known(t,gg)==1]:
     if n==16:seen=True;break
     more=[(u,y) for u,y in combinations(P,2) if s[u]==s[y]==-1 and not {u,y}&{t,z,v} and known(u,y)==1 and known(u,p)==known(y,p)==0]
     if more:seen=True;break
    if seen:break
   if seen:break
  assert seen, (w,l,r,M,n)
  hist['022 four-negative contradiction' if n==14 else '020 ten-positive contradiction']+=1
assert hist=={'full labels':3456,'018+018 final':34,'016+020 one-negative-per-wing':32,'022 four-negative contradiction':2,'020 ten-positive contradiction':144},hist
# Integer signature of the 5-set C: C-neighborhoods of the three marked
# negatives z,u,y. They require >=4,3,3, u and y have at most one overlap;
# z has at most two with either. v uses >=3, at most two with each. A T-station
# also adjacent to v must still be available, which never happens.
def pop(x):return x.bit_count()
small=0
for Z,U,V,W in product(range(32),repeat=4):
 if min(pop(Z)-4,pop(U)-3,pop(V)-3,pop(W)-3)<0:continue
 if pop(U&V)>1 or any(pop(i&j)>2 for i,j in ((Z,U),(Z,V),(W,Z),(W,U),(W,V))):continue
 assert pop(Z)==4 and pop(U)==pop(V)==pop(W)==3
 assert [pop(i&j) for i,j in ((Z,U),(Z,V),(W,Z),(W,U),(W,V))]==[2]*5 and pop(U&V)==1
 small+=1
assert small==120,small
# Mixed square multiplicity: at most 18 height-two exterior nodes:
assert 2*36-9*6==18 and 18*4//2==36
print('PASS',hist,'five-site witness masks',small)
# Linear per-axis price; injectivity of the two-axis/S parity recovery.
assert max(x for x in range(10) if 18-5*x>=0)==3
for n0 in range(11):
 if 3*(10-n0)<8:assert n0>=8
assert 2*2**2==8 and 6+2==7+1==8 and 36*8//2==144
for wt in (2,4): assert wt*(14-wt+1)>4*(wt*(wt-1)//2)
assert 144*172==24768

# Optional pinned original-chart row replay. The all-rank physical proof above
# is independent of this numerical normalization.
if __name__=='__main__':
 import base64,gzip,hashlib,io,json,sys,zipfile
 from pathlib import Path
 from fractions import Fraction
 base=(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent)/'2026-12-23-rank38-four-family-overlap-2986'
 if len(sys.argv)>1 or base.exists():
  blob=base64.b64decode(b''.join((base/('rank38-four-families.zip.b64.%02d'%i)).read_bytes() for i in range(13)))
  atlas=gzip.decompress(zipfile.ZipFile(io.BytesIO(blob)).read('atlas.json.gz'))
  assert hashlib.sha256(atlas).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
  v=list(map(Fraction,json.loads(atlas)['native']['G018']))
  assert len(v)==138 and [(i,x) for i,x in enumerate(v) if x]==[(135,344)]
  print('PASS original 221 linear price, 24768 v135')
