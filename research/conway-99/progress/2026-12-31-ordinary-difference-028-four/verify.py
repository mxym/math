"""Complete eight-split four-core and one-station certificates, standard library only."""
from itertools import combinations,product
from math import lcm,comb
from fractions import Fraction as F
from collections import Counter

def bits(a):return (i for i in range(a.bit_length())if a>>i&1)
def inv(mat):
 n=len(mat);a=[[F(y)for y in row]+[F(i==j)for j in range(n)]for i,row in enumerate(mat)]
 for i in range(n):
  t=a[i][i];assert t>0
  a[i]=[v/t for v in a[i]]
  for j in range(n):
   if j!=i:
    t=a[j][i];a[j]=[v-t*w for v,w in zip(a[j],a[i])]
 return [r[n:]for r in a]
cols=(43,86,89,101,149,172,178,202)
G=[sum(1<<(8+j)for j,c in enumerate(cols)if c>>i&1)for i in range(8)]+list(cols)
S=[]
for a,b in product(range(256),repeat=2):
 if a.bit_count()!=4 or b.bit_count()!=4:continue
 q=a|b<<8
 if q>(q^65535):continue
 d=[(g&(q if q>>v&1 else q^65535)).bit_count()for v,g in enumerate(G)]
 if 4 not in d and sum(d[i]for i in bits(a))>=11:S.append((a^255)|b<<8)
assert len(S)==9
V=[[1-2*(s>>i&1)for i in range(16)]for s in S]
K=[[27*(i==j)+1-9*(g>>j&1)for j in range(16)]for i,g in enumerate(G)]
I=inv(K);d=lcm(*(x.denominator for row in I for x in row));B=[[int(v*d)for v in row]for row in I];assert d==14805
native=[[63*sum(V[i][v]*I[v][w]*V[j][w]for v,w in product(range(16),repeat=2))/4 for j in range(9)]for i in range(9)]

assert all((235*v).denominator==1 for row in native for v in row)
L=[[int(v*235)for v in row]for row in native]

def psd(G):
 m=[r[:]for r in G];d=1;n=len(m)
 for i in range(n):
  p=m[i][i]
  if p<0:return False
  if p==0:
   if any(m[j][i]for j in range(i+1,n)):return False
   continue
  for j in range(i+1,n):
   for k in range(i+1,n):
    t=p*m[j][k]-m[j][i]*m[i][k];assert t%d==0;m[j][k]=t//d
  d=p
 return True


sg=[1]*8+[-1]*8
TT=[(sum(1<<j for j in range(16)if v[j]*s!=sg[j]),[x*s for x in v])for v in V for s in (1,-1)]
def proj2(v,w):return 63*sum(x*sum(B[i][j]*y for j,y in enumerate(w)) for i,x in enumerate(v)) 
def parts(a):
 if not a:yield [];return
 i=a[0];b=a[1:]
 for p in parts(b):yield [[i]]+p
 for j in b:
  for p in parts([x for x in b if x!=j]):yield [[i,j]]+p
def pats():
 for i in range(8):
  for j in range(8,16):yield (1<<i|1<<j,0)
 for x,y in combinations(range(8),2):
  J=[j for j in range(8,16)if G[x]&G[y]&(1<<j)]
  for u,v in combinations(J,2):
   a=1<<x|1<<y|1<<u|1<<v
   for z in range(8):
    for h in range(8,16):
     b=1<<z|1<<h
     if not a&b and not (G[z]|G[h])&a:yield a,b

n=5
def allroots():
 data=set()
 for m,b in pats():
  c=[(k,v)for k,v in TT if k&m==m and not k&b]
  if len(c)<n:continue
  a=[s*(1 if m>>j&1 else -1 if b>>j&1 else 0)for j,s in enumerate(sg)]
  W=[[2*x for x in a]]+[v for k,v in c];pr=[[proj2(o,p)for p in W]for o in W]
  for I in combinations(range(len(c)),n):
   for P in parts(list(I)):
    mat=[[16]+[-7]*n]+[[-7]+[14 if i==j else 0 if any(i in q and j in q for q in P)else 3 for j in I]for i in I]
    t=[0]+[x+1 for x in I]
    if not psd([[4*d*mat[i][j]-pr[x][y]for j,y in enumerate(t)]for i,x in enumerate(t)]):continue
    D=tuple((t-1,s-1)for t in range(1,n+1)for s in range(t+1,n+1)if not mat[t][s]);ss=tuple(c[i][0]for i in I)
    vals=tuple(((ss[i]&ss[j]&255).bit_count(),(ss[i]&ss[j]&65280).bit_count())for i,j in combinations(range(n),2))
    data.add((int(bool(b)),D,vals))
 return data
from itertools import permutations
def gen(data):
 new=set()
 for b,D,v in data:
  c=dict(zip(combinations(range(n),2),v))
  for p in permutations(range(n)):
   cp=lambda x,y:tuple(sorted((p[x],p[y])))
   H=tuple((i,j)for i,j in combinations(range(n),2)if cp(i,j)in D)
   if sorted(tuple(sorted(t))for t in H)!=[(2*i,2*i+1)for i in range(len(H))]:continue
   new.add((b,H,tuple(c[cp(i,j)]for i,j in combinations(range(n),2))))
 return sorted(new)
def exterior(b,pair,v,w):
 # residual same/opposite: for simplex orth splits (w dot=7) opposing counts 0; for matched (w dot=4) agreement counts 0.
 rhs=[];pp=list(combinations(range(n),2))
 for (i,j),(a0,b0),(a1,b1)in zip(pp,v,w):
  cap=4+2*b
  ov=a0+b0+a1+b1-(2+2*b)
  z=(ov-4 if(i,j)in pair else 7-ov)
  if not 0<=z<=cap:return None
  rhs.append(z)

 return tuple(rhs)
if __name__=='__main__':
 src=allroots();full=gen(src);T=Counter();O=set();print('src',len(src),'full',len(full),flush=True)
 for b,P,v in full:
  for bb,Y,w in full:
   if bb!=b or P!=Y:continue
   T[b,'tested']+=1
   ext=exterior(b,P,v,w)
   if ext==None:continue
   T[b,'pass']+=1;O.add((b,P,ext))
 print('paired',T,'surviving',len(O),flush=True)
 assert len(src)==108 and len(full)==454 and T==Counter({(0,'tested'):17764,(1,'tested'):23760}) and not O
 print('PASS: at most four genuine 018 decompositions on every ordinary-pair short 028.')
