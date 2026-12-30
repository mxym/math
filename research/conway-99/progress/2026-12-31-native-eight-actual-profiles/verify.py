from itertools import combinations as C, permutations as P,product
from collections import Counter,defaultdict
import sys
# For the union of two K4s cliques (matching between sides), atoms have
# equal counts in both cliques. List all low multiplicities except 0,1.
def patterns():
 yield [tuple(x)for x in C(range(4),2)]
 for x in range(4):yield [tuple(i for i in range(4)if i!=x)]+[tuple(sorted((i,x)))for i in range(4)if i!=x]
 yield [tuple(range(4))]
def popk():
 out=set()
 for a,b in product(patterns(),repeat=2):
  if sorted(map(len,a))!=sorted(map(len,b)):continue
  for B in P(b):
   if any(len(u)!=len(v)for u,v in zip(a,B)):continue
   cross=[[(1 if i==j else 8)-sum(i in u and j in v for u,v in zip(a,B))for j in range(4)]for i in range(4)]
   if min(map(min,cross))<0:continue
   Q=Counter(sum(1<<i for i in u)+sum(16<<j for j in v)for u,v in zip(a,B))
   for i,j in product(range(4),repeat=2):Q[(1<<i)+(16<<j)]=cross[i][j]
   Q[0]=99-sum(Q.values());Q=+Q
   assert all(sum(n for m,n in Q.items()if m>>i&1)==22 for i in range(8))
   out.add(tuple(sorted(Q.items())))
 return sorted(out)
def ek(i,j):return i//4==j//4 or i%4==j%4


from functools import lru_cache
from math import comb
def stable(g):
 return all(g[i]>=0 for i in g)
def side():
 out=[]
 def rec(T,a,x):
  if x==5:
   L=a+[t for t,v in T.items() for _ in range(v)];out.append(tuple(sorted(L)));return
  S=list(C(range(4),3))+[tuple(range(4))];z=S[x];pairs=list(C(z,2));mx=min(T[t]for t in pairs)
  for k in range(mx+1):
   nxt=T.copy()
   for t in pairs:nxt[t]-=k
   rec(nxt,a+[z]*k,x+1)
 rec({t:(8 if (t[1]-t[0])%2==0 else 1)for t in C(range(4),2)},[],0)
 return sorted(set(out))
def orbit(pro):
 perm=[tuple((j+i*sgn)%4 for i in range(4))for j,sgn in product(range(4),(1,-1))]
 P=[tuple(a)+tuple(t+4 for t in b)for a,b in product(perm,repeat=2)];P+=[tuple(t^4 for t in a)for a in P]
 T=[{m:sum(1<<p[i]for i in range(8)if m>>i&1)for m in range(256)}for p in P]
 seen=set(pro);out=[]
 while seen:
  q=min(seen);orb={tuple(sorted((t[m],v)for m,v in q))for t in T};assert orb<=seen;seen-=orb;out.append((q,len(orb)))
 return out
def raw():
 a=side();out=set()
 for L,R in product(a,repeat=2):
  if Counter(map(len,L))!=Counter(map(len,R)):continue
  L=Counter(L);R=Counter(R)
  # Order the small row multiplicities first, avoiding permutations of repeated atoms.
  lbl=sorted(L,key=lambda i:(L[i],i));rb=list(R)
  def rec(k,rs,used,acc):
   if k==len(lbl):
    q=Counter(acc);q.update({(1<<i)+(16<<j):8-used[4*i+j]for i,j in product(range(4),repeat=2)})
    q[0]=99-sum(q.values());q=+q
    assert all(sum(v for m,v in q.items()if m>>i&1)==22 for i in range(8))
    out.add(tuple(sorted(q.items())));return
   l=lbl[k];u=L[l];base=sum(1<<i for i in l)
   opts=[j for j in range(len(rs))if rs[j] and len(rb[j])==len(l)]
   def fill(t,n,r,v,c):
    if not n:rec(k+1,r,v,c);return
    if sum(r[j]for j in opts[t:])<n:return
    j=opts[t];x=rb[j];d=min(n,r[j],min(8-v[4*i+j0]for i in l for j0 in x))
    for ct in range(d+1):
     r2=r[:];r2[j]-=ct;v2=v[:]
     for i in l:
      for j0 in x:v2[4*i+j0]+=ct
     fill(t+1,n-ct,r2,v2,c+[base+sum(16<<i for i in x)]*ct)
   fill(0,u,rs,used,acc)
  rec(0,[R[r]for r in rb],[0]*16,[])
 return out

def psd(X):
 while X:
  r=len(X);p=X[0][0]
  if p<0:return False
  if p==0:
   if any(X[0]):return False
   X=[row[1:]for row in X[1:]]
  else:
   Y=[[p*X[i][j]-X[i][0]*X[j][0]for j in range(1,r)]for i in range(1,r)]
   g=gcd(*(z for row in Y for z in row)) if Y else 1
   X=Y if g<=1 else [[z//g for z in row]for row in Y]
 return True

from math import gcd
from pathlib import Path
import json
def gram(Q,n,edge,r):
 ids=[i for i in range(n)if i!=r];marks=[(m,v)for m,v in Q if m>>r&1];h=[-5 if edge(r,i) else 4 for i in ids]
 return psd([[27*(22 if i==j else -5 if edge(i,j)else 4)+h[t]*h[x]-sum(v*(9*(m>>i&1)-2)*(9*(m>>j&1)-2)for m,v in marks)for x,j in enumerate(ids)]for t,i in enumerate(ids)])
def star(Q,n):
 for m,k in Q:
  for i in range(n):
   if m>>i&1:continue
   l=sum(v for b,v in Q if b>>i&1 and not (b&m))
   if l<4:return False
   a,r=divmod(4*k,l)
   if l*a*(a-1)//2+a*r>k*(k-1):return False
 return True
def groups(Q,p):
 ts=[[sum(1<<p[i]for i in range(8)if m>>i&1)for m in range(256)]for p in p]
 d=set(Q);out=[]
 while d:
  q=min(d);orb={tuple(sorted((t[m],v)for m,v in q))for t in ts};assert orb<=d;d-=orb;out.append((q,len(orb)))
 return out
def gen(mode):
 if mode=='K':
  pp=[tuple(p)+tuple(i+4 for i in p)for p in P(range(4))];pp+=[tuple(i^4 for i in p)for p in pp];d=groups(popk(),pp);edge=ek
 elif mode=='C':
  d=orbit(raw());edge=lambda i,j:i//4==j//4 and (i-j)%2
 else:assert False
 print('orbits',mode,len(d),flush=True)
 t1=[(q,n)for q,n in d if star(q,8)]
 l=[(q,n)for q,n in t1 if all(gram(q,8,edge,i)for i in range(8))]
 print('star',len(t1),sum(n for q,n in t1),'Gram',len(l),sum(n for q,n in l),flush=True)
 return l

from itertools import combinations_with_replacement as CR
from collections import Counter
from math import comb
def data(Q,a=0):
 H=sorted(b for b in Q if b>>a&1);E=sorted(b for b in Q if b>>a&1==0)
 R=[]
 for b in E:R.append(('b',b,Q[b]))
 for i,v in enumerate(H):
  R.append(('d',i,14*Q[v]))
  for k in range(8):
   if v>>k&1==0:R.append(('f',(i,k),4*Q[v]))
 for i,j in CR(range(len(H)),2):
  if i!=j:R.append(('p',(i,j),2*Q[H[i]]*Q[H[j]]))
  elif Q[H[i]]>1:R.append(('p',(i,i),Q[H[i]]*(Q[H[i]]-1)))
 def cols():
  for b in E:
   for s in CR([i for i,v in enumerate(H)if b&v==0],4):
    t=Counter(s)
    if all(h<=Q[H[i]]for i,h in t.items()):yield b,t
 return R,cols
def colval(k,t,b,m):
 if k=='b':return int(t==b)
 if k=='d':return m[t]
 i,j=t
 if k=='f':return m[i]*(b>>j&1)
 return comb(m[i],2) if i==j else m[i]*m[j]

def main():
 P=Path(__file__).resolve().parent;zz=json.loads((P/'prices.json').read_bytes());out={};terms=cols0=0;mingap=None
 for mode in ('K','C'):
  qs=gen(mode);assert len(qs)==len(zz[mode])=={'K':7,'C':5}[mode]
  live=[]
  for m,((q,mult),entry)in enumerate(zip(qs,zz[mode])):
   if entry is None:live.append((q,mult));continue
   a,z=entry;assert type(a)==int and a in range(8)
   R,cc=data(dict(q),a);assert len(set(i for i,v in z))==len(z)and all(type(i)==type(v)==int and 0<=i<len(R)and v for i,v in z)
   w=[(R[i][0],R[i][1],v)for i,v in z];rhs=sum(R[i][2]*v for i,v in z);assert rhs<0
   n=0
   for b,h in cc():assert sum(v*colval(k,t,b,h)for k,t,v in w)>=0;n+=1
   cols0+=n;terms+=len(z);mingap=-rhs if mingap is None else min(mingap,-rhs)
   print('PASS',mode,m,'anchor',a,n,'columns',len(z),'terms; deficit',-rhs)
  assert [m for q,m in live]=={'K':[1,1],'C':[4]}[mode]
  print('RETAINED',mode,live);out[mode]=live
 assert terms==412
 print('PASS totals',terms,'signed terms;',cols0,'block columns; minimum strict deficit',mingap)
 return out
if __name__=='__main__':main()
