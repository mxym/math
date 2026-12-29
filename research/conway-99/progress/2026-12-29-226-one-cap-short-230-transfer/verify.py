"""Complete shared-zero-cap two-field search. Python integers only."""
from pathlib import Path
from itertools import permutations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rowgen import pairs,ix,gen
p=Path(__file__).resolve().parent
ws=[tuple(map(int,l.split()))for l in (p/'prices.txt').read_text().splitlines()]
idx=[ord(c)-65 for c in (p/'index.txt').read_text().strip()]
assert len(ws)==23 and all(len(w)==17 for w in ws) and len(idx)==3595
def bit(v,i):return (v>>i)&1
def support(v):
 while v:
  l=v&-v;yield l.bit_length()-1;v-=l
def image(v,g):return sum(1<<g[x]for x in support(v))
def perm(g):
 return (0,*[x+1 for x in g],*[ix[tuple(sorted((g[i],g[j])))]for i,j in pairs])
def orbits(S,gg):
 re=set(S);out=[]
 while re:
  a=min(re);re.remove(a);o=[a]
  for v in o:
   for g in gg:
    y=image(v,g)
    # the orbit relation is applied only inside this candidate family
    if y in re:re.remove(y);o.append(y)
  out.append((a,len(o)))
 return out
def c2(n):return n*(n-1)//2
P=10
S=[q[-1]for q in gen()if q[0]==1];assert len(S)==len(set(S))==20160
N=[0]*99
def ed(i,j):N[i]|=1<<j;N[j]|=1<<i
for i in range(14):
 ed(0,i+1)
 if i%2==0:ed(i+1,i+2)
for (i,j),k in ix.items():ed(i+1,k);ed(j+1,k)
assert all(N[i].bit_count()==14 for i in range(15)) and all(v.bit_count()==2 for v in N[15:])
F=tuple(perm([(j^2)if sw else j for j in range(4)]+[4+2*h[j//2]+(j%2^bit(mask,j//2))for j in range(10)])for sw in (0,1)for h in permutations(range(5))for mask in range(32))
assert len(F)==7680 and len(set(F))==len(F)
small=[]
for i in [0,*range(4,14,2),*range(5,12,2)]:
 g=list(range(14))
 if i==0:g[:4]=[2,3,0,1]
 elif i%2==0:g[i:i+2]=[i+1,i]
 else:g[i-1:i+3]=[i+1,i+2,i-1,i]
 small.append(perm(g))
assert set(small)<=set(F)
Tpool=sum(1<<x for (i,j),x in ix.items()if i>=4 and j>=4)
ind=lambda w:all(not N[i]&w for i in support(w))
def check(b,c,w):
 A=b&~c;B=c&~b;R=b&c
 assert A.bit_count()==B.bit_count()==11
 K=[(N[i]&A).bit_count()for i in range(15)]
 nearcost=sum(c2(K[i]-(2 if bit(P,i)else 0 if bit(R,i)else 1))for i in range(15)if not bit(A|B,i))
 rhs=[22+12*bit(A,i)-K[i]-sum(K[j]for j in support(N[i]&32767))for i in range(15)]
 rhs.extend([154-sum(K),sum(K[i]for i in support(P))-sum(K[i]for i in range(15)if bit(R,i))])
 price=nearcost+sum(x*y for x,y in zip(w,rhs))
 for x in range(15,99):
  V=N[x];y=sum(w[j]for j in support(V))+w[15]+bit(R,x)*w[16]
  if bit(A,x):continue
  if bit(B,x):price-=4*y;continue
  r=bit(R,x);l=max((V&A).bit_count(),(V&B).bit_count());h=min(3-r,4-4*r+(V&P).bit_count()-(V&R).bit_count())
  if l>h:return 999
  price+=min(c2(k-1+r)-y*k for k in range(l,h+1))
 return price-2
rr=orbits(S,small);assert [c for a,c in rr]==[3840,1920,1920,3840,7680,960]
m=0;gap=999;lengths=[]
for i,(a,n)in enumerate(rr):
 st=[g for g in F if image(a,g)==a];assert len(st)*n==7680
 X=[b for b in S if (a&~b).bit_count()==11 and not a&b&Tpool and ind(a&~b) and ind(b&~a)]
 J=orbits(X,st);lengths.append(len(J));assert sum(x for _,x in J)==len(X)
 for b,nr in J:
  g=check(a,b,ws[idx[m]]);assert g>0,(i,m,g);gap=min(gap,g);m+=1
 print("PASS",i,"orbit",n,"pair candidates",len(X),"representatives",len(J),flush=True)
assert lengths==[771,362,288,702,1313,159]and m==3595 and gap==1
print('PASS 20160 single-source rows; 3595 paired orbits; 23 integer prices; least strict gap',gap)
