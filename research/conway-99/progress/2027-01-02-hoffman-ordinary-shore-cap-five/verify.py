"""Zhang, Yongxian. Exact integer verification of the hypothetical 99-graph census."""
from pathlib import Path
import json,sys
from itertools import combinations,product,permutations
sys.path.insert(0,str(Path(__file__).resolve().parent))
from front import domains,K,P,N,bits,D as CORE,push
def choose(n,k):return (sum(1<<i for i in c) for c in combinations(range(n),k))
def covers():
 # Root B-out at the 3 B-pins, using only its degree and incidence with the other 8 B.
 data=set()
 for s in [(4,3),(4,2,2),(3,3,2),(3,2,2,2),(2,2,2,2,2),(-4,3),(-4,2,2)]:
  G=[0]*11;p=0
  for n in s:
   for i in range(1,abs(n)):
    a,b=p+(0 if n<0 else i-1),p+i;G[a]|=1<<b;G[b]|=1<<a
   p+=abs(n)
  for out in combinations(range(11),3):
   O=sum(1<<i for i in out);v=[i for i in range(11)if not O>>i&1]
   if any(G[i]&~O for i in v)or not any(G[i]&O for i in out):continue
   def form(perm):
    a,b,c=perm
    k=tuple((G[i]>>j)&1 for i,j in [(a,b),(a,c),(b,c)])
    t=tuple(sorted(sum(((G[i]>>j)&1)<<l for l,j in enumerate(perm))for i in v))
    return(k,t)
   data.add(min(map(form,permutations(out))))
 res=set()
 for ee,M,B,H in domains():
  out=(0,1,2);v=range(3,11)
  def form(perm):
   a,b,c=perm
   return tuple(B[i]>>j&1 for i,j in [(a,b),(a,c),(b,c)]),tuple(sorted(sum(((B[i]>>j)&1)<<l for l,j in enumerate(perm))for i in v))
  res.add(min(map(form,permutations(out))))
 assert len(data)==3 and data==res
def tab(F,extra):
 e,M,B,H=F
 S=[p<<8 for p in P]+[K[i]|sum(((H[j]>>i)&1)<<(j+16) for j in range(3))for i in range(8)]+[x<<8|(g&7)<<16 for x,g in zip(H,B)]
 assert len(S)==19 and all((S[i]>>j)&1==(S[j]>>i)&1 for i in range(19)for j in range(19))
 D=[4*(M>>i&1)for i in range(8)]+[0]*8+[4-(x>>3).bit_count()for x in B[:3]]
 R={}; T=[]
 def row(k,v):assert k not in R;R[k]=len(T);T.append(v)
 for i in range(24):row(('cnt',i),1 if i<16 else 8)
 row('C',8);row('d',112-sum(D));row('d2',224-sum(t*t for t in D))
 for i in range(19):
  row(('C',i),D[i]);row(('d',i),16-D[i]-sum(D[t]for t in bits(S[i])));row(('n',i),14-S[i].bit_count())
  for j in range(i):row(('p',i,j),2-(S[i]>>j&1)-(S[i]&S[j]).bit_count())
 oldlen=len(T)
 if extra:
  for j,v in enumerate(N):
   d=4-(v&~M).bit_count()
   row(('C-',j),d);row(('d-',j),16-d-sum(D[i]for i in bits(v)));row(('n-',j),8)
   for i in range(19):
    row(('p-',j,i),2-int(i<8 and v>>i&1)-sum((S[i]>>p)&1 for p in bits(v)))
   for i in range(8):row(('eq',j,i),0)
  for i in range(8):row(('hi',i),1)
  for i,j in combinations(range(8),2):row(('nn',i,j),2-(N[i]&N[j]).bit_count())
 def prototypes():
  for j,v in enumerate(N):
   for h in choose(8,2):yield j,v|h<<8,4-(v&~M).bit_count(),0
  for j in range(3,11):
   for h in choose(8,2+B[j].bit_count()):yield j+5,h<<8|(B[j]&7)<<16,0,0
  for i,h0 in product(range(8),range(4)):
   for h,t in product(choose(8,h0),(0,1,2,4)):
    v=(1<<i)|h<<8|t<<16;d=3-int(not M>>i&1)-h0+t.bit_count()
    if 0<=d<=4:yield 16+i,v,d,0
    if M>>i&1 and h0==0 and t:yield 16+i,v,0,1
 def cols():
  for j,v,d,c in prototypes():
   if any((S[i]&v).bit_count()>2-(v>>i&1)for i in range(19)):continue
   pts=list(bits(v));a=[(R['cnt',j],1),(R['C'],c),(R['d'],d),(R['d2'],d*d)]
   for i in pts:
    a.extend([(R['C',i],c),(R['d',i],d),(R['n',i],1)])
    a.extend((R['p',i,t],1)for t in pts if t<i)
   if any(h and T[r]==0 for r,h in a):continue
   if not extra:yield a;continue
   if j<8:yield a+[(R['eq',j,i],-1)for i in bits((v>>8)&255)]
   elif j<16:yield a
   else:
    for n in range(8):
     b=[(R['C-',n],c),(R['d-',n],d),(R['n-',n],1)]+[(R['p-',n,i],1)for i in pts]
     if all(not h or T[r] for r,h in b):yield a+b
  if extra:
   for i in range(8):
    for n,z in combinations(range(8),2):
     if (N[n]&N[z]).bit_count()!=1:continue
     a=[(R['hi',i],1),(R['nn',n,z],1)]
     for j in (n,z):
      a.extend([(R['eq',j,i],1),(R['p-',j,i+8],1)])
      a.extend((R['p-',j,k],1)for k in bits(S[i+8]))
     if all(T[r] or r in (R['eq',n,i],R['eq',z,i])for r,h in a):yield a
 return T,cols()
def main():
 if not __debug__:raise RuntimeError('enable assertions')
 D=Path(__file__).resolve().parent;covers();F=domains()
 assert any({push(k,p) for k in N}==set(CORE)for p in permutations(range(8))) # reverse the two shores
 for ee,M,unusedB,O in F:
  assert M in K and all((O[i]&O[j]).bit_count()==(1 if (i,j)==(0,1) else 2)for i,j in combinations(range(3),2))
 certs=sorted(sum((json.loads(f.read_text())for f in sorted(D.glob('prices-*.json'))),[]));assert len(F)==len(certs)==120
 tot=[0,0];sg=[0,0];terms=0;gap=10**100;n=0
 for idx,(i,ex,ncol,price)in enumerate(certs):
  assert i==idx and ex in(0,1);T,C=tab(F[i],ex);v=[0]*len(T);seen=set()
  for r,k in price:assert r not in seen and 0<=r<len(T) and type(k)is int and k;v[r]=k;seen.add(r)
  g=-sum(a*b for a,b in zip(v,T,strict=True));assert g>0
  nc=0
  for col in C:
   assert sum(v[r]*j for r,j in col)>=0;nc+=1
  assert nc==ncol and nc>0,(idx,nc,ncol)
  tot[ex]+=nc;sg[ex]+=1;terms+=len(price);gap=min(g,gap);n+=1
 print('signed-six',len(F), 'parents; prices',sg,'columns',tot,'integer terms',terms,'minimum contradiction',gap,'PASS')
if __name__=='__main__':main()
