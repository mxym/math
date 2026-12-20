# Python 3 only; no floating point, solver, network or external input.
from itertools import product,permutations,combinations_with_replacement
from collections import Counter,defaultdict
from functools import lru_cache
NSTR=["101020020002101/101101101020101/020101101200020/020101002020101/101101020101101/101020200101020/101002101020020/101020101101101/020200020101101/002101020101020/020101101101101/200020101020101/020020101101002/101101101101020/101101020020200","011002110011110/200020002200002/011200110011110/002011011110110/020200200002002/200011011110110/110011110002011/002200002020200/110011110200011/011110002110011/200002020002200/011110200110011/110110011011002/002002200200020/110110011011200"]
WIT=[[12,13,21,22,24,26,37,38,46,51,59,60,65,70,81,87,89,103,104,105,121,122,123,135,137,144,145,159,163,168],[0,1,10,12,13,25,35,47,56,57,62,68,69,89,90,96,97,105,106,109,121,128,129,133,142,143,144,146,147,157]]
HOMS=[q for q in product(range(3),repeat=5) if sorted(Counter(q).values())==[1,2,2]]
def hue(q):return next(h for h in range(3) if q.count(h)==1)
WORDS=[(u,v) for u in HOMS for v in HOMS if hue(u)==hue(v)]
P5=list(permutations(range(5)))
def caps(n):
 col=[];point=[]
 for k,(u,v) in enumerate(WORDS):
  h=hue(u);cs=[[n[3*i+a][3*j+b] for j,b in enumerate(v)] for i,a in enumerate(u)]
  forced=[(i,j) for i,j in product(range(5),repeat=2) if cs[i][j]==2]
  if len({i for i,j in forced})<len(forced) or len({j for i,j in forced})<len(forced):continue
  def xy(i,j):return 15*(3*i+u[i])+3*j+v[j]
  for p in P5:
   if all(cs[i][p[i]] for i in range(5)) and all(p[i]==j for i,j in forced):
    col.append([h]+[3+xy(i,j) for i,j in product(range(5),repeat=2)]+[228+9*i+3*a+h for i,a in enumerate(u+v)]+[318+xy(i,p[i]) for i in range(5)])
    point.append(k)
 b=[10]*3+[4-v for r in n for v in r]+[4-2*int(a==h) for i,a,h in product(range(10),range(3),range(3))]+[v for r in n for v in r]
 return point,col,b
def templates(points):
 # No prior signed-row or binary-component condition is used.
 def code(q):return sum(1<<(3*(3*i+a)) for i,a in enumerate(q))
 T=sum(2<<(3*k) for k in range(30));hs=[[] for _ in range(3)]
 for i in sorted(set(points)):
  u,v=WORDS[i];hs[hue(u)].append((i,code(u+v)))
 groups=[]
 for L in hs:
  groups.append([(a+b,i,j) for (i,a),(j,b) in combinations_with_replacement(L,2)])
 last=defaultdict(list)
 for o,v,w in groups[2]:last[o].append((v,w))
 for a,i,j in groups[0]:
  for b,k,l in groups[1]:
   for v,w in last.get(T-a-b,()):yield (i,j,k,l,v,w)

from functools import lru_cache
from itertools import permutations,product
ALL6=(1<<36)-1
def arc(s,t):return 1<<(6*s+t)
def Mgraph(f):return sum(arc(s,t) for s,t in product(range(6),repeat=2) if f(s,t))
PER6=list(permutations(range(6)));PM6=[sum(arc(s,t) for s,t in enumerate(p)) for p in PER6]
@lru_cache(None)
def cycles(q):
 by=[[j for j,y in enumerate(q) if y==h] for h in range(3)]
 assert all(len(v)==2 for v in by)
 ret=[]
 for a,b in product(range(2),repeat=2):
  left={by[0][0],by[1][a],by[2][b]}
  ret.append(Mgraph(lambda s,t:(s in left)!=(t in left) and q[s]!=q[t]))
 return tuple(ret)
@lru_cache(None)
def arcs_for(q,r,N):
 out=[];par=[3*h for h in q]
 for k,p in enumerate(PER6):
  c=[0]*9
  for s,t in enumerate(p):c[par[s]+r[t]]+=1
  if tuple(c)==N:out.append(PM6[k])
 return tuple(out)

def configs(n,words):
 # Group sites in three true-hue pairs. q(x) denotes the actual colour of a prism site mapped to z=x.
 x=[WORDS[k][0] for k in words];y=[WORDS[k][1] for k in words]
 qs=list(zip(*x))+list(zip(*y))
 cycles0=[cycles(q) for q in qs]; qq0=(0,0,1,1,2,2)
 def mat(i,j,swap):return tuple(n[3*j+b][3*i+a] if swap else n[3*i+a][3*j+b] for a,b in product(range(3),repeat=2))
 A=[[arcs_for(qs[i],qs[j+5],mat(i,j,False)) for j in range(5)] for i in range(5)]+[[arcs_for(qs[j+5],qs[i],mat(j,i,True)) for i in range(5)] for j in range(5)]
 for O in cycles(qq0):
  DIAG=sum(arc(s,s) for s in range(6));D=ALL6^O^DIAG
  avail=[list(t) for t in cycles0]
  def can(i,oc):
   others=range(5,10) if i<5 else range(5);L=[]
   for j,k in enumerate(others):
    ok=A[i][j];L.append([p for p in ok if not (p&D&~oc) and any(not(p&D&~z) for z in avail[k])])
   if not all(L):return False
   L.sort(key=len);R1=(ALL6^D)|oc;R2=(ALL6^D)&oc
   su=[0]*6;tu=[0]*6
   for k in range(4,-1,-1):
    union=0
    for z in L[k]:union|=z
    su[k]=su[k+1]|union;tu[k]=tu[k+1]|(su[k+1]&union)
   if R1&~su[0] or R2&~tu[0]:return False
   last=set(L[-1])
   def check(k,r1,r2):
    if r1&~su[k] or r2&~tu[k]:return False
    if k==4:return not r2 and r1 in last
    for pm in L[k]:
     if pm&~r1:continue
     if check(k+1,r1&~(pm&~r2),r2&~pm):return True
    return False
   return check(0,R1,R2)
  while all(avail):
   sz=sum(map(len,avail))
   for i in range(10):
    avail[i]=[p for p in avail[i] if can(i,p)]
    if not avail[i]:break
   if sz==sum(map(len,avail)):break
  if not all(avail):continue
  def code(e):return sum(1<<(3*(6*i+j)) for i in range(6) for j in range(i+1,6) if (e&arc(i,j)))
  sets=[tuple(map(code,ls)) for ls in avail];A0={sum(terms) for terms in product(*sets[:5])}
  if any(sum(terms) in A0 for terms in product(*sets[5:])):return True
 return False

def mock():
 # A positive control for the station balance test, not for the full Conway parameters.
 order=[0,3,4,1,2,5];pi=[0,1,1,2,2];qs=[[(s//2+a)%3 for s in range(6)] for a in pi]
 v=[tuple(q[s] for q in qs) for s in range(6)]
 rows=[WORDS.index((w,w)) for w in v];n=[[0]*15 for _ in range(15)]
 C=ALL6^cycles((0,0,1,1,2,2))[0]^sum(arc(s,s) for s in range(6))
 H=[[0]*6 for _ in range(6)];ds=[0,1,1,-1,-1]
 target=lambda s,t:2-int(s==t)-2*bool(C&arc(s,t))
 figs=[[[0]*6 for _ in range(6)] for j in range(5)]
 for i in range(5):
  H=[[0]*6 for _ in range(6)]
  for j in range(5):
   for p,s in enumerate(order):
    t=order[(p+ds[(i+j)%5])%6];n[3*i+qs[i][s]][3*j+qs[j][t]]+=1;H[s][t]+=1;figs[j][s][t]+=1
  assert all(H[s][t]==target(s,t) for s,t in product(range(6),repeat=2))
 assert all(B[s][t]==target(s,t) for B in figs for s,t in product(range(6),repeat=2))
 assert configs(n,rows)
def sides():
 w=sorted(set(permutations([0,0,1,1,2,2])))
 b=[sum(1<<(3*(3*i+h)) for i,h in enumerate(q)) for q in w]
 T=sum((1 if i//2==a else 2)<<(3*(3*i+a)) for i,a in product(range(6),range(3)))
 by=defaultdict(list)
 for i,j in combinations_with_replacement(range(90),2):by[b[i]+b[j]].append(i)
 return sum(l>=k for i,j,k in combinations_with_replacement(range(90),3) for l in by.get(T-b[i]-b[j]-b[k],()))
def run():
 assert sides()==3324;mock();print('3324 one-side multisets; injected row and column example accepted')
 for num,s in enumerate(NSTR):
  n=[list(map(int,r)) for r in s.split('/')]
  rank={}
  for r in n:
   y=sum((x%2)<<i for i,x in enumerate(r))
   while y:
    k=y.bit_length()-1
    if k not in rank:rank[k]=y;break
    y^=rank[k]
  assert len(rank)==4 and sum(any(n[3*i+a][3*j+b]%2 for a,b in product(range(3),repeat=2)) for i,j in product(range(5),repeat=2))==20
  point,col,b=caps(n);sums=Counter(x for w in WIT[num] for x in col[w])
  assert (len(point),len(set(point)),len(WIT[num]))==(170,150,30)
  assert [sums[k] for k in range(543)]==b
  count=0
  for q in templates(point):
   count+=1;assert not configs(n,q)
  assert count==1455;print(num, len(col),len(set(point)),count,'no dipole')
if __name__=='__main__':run()

