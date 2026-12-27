from itertools import combinations
from collections import Counter
from fractions import Fraction as Q
from math import lcm
import json,zlib,base64,sys
R=(53,77,83,106,154,166,169,212)
A=tuple(i<<8 for i in R)+tuple(sum(((r>>j)&1)<<i for i,r in enumerate(R))for j in range(8))
def bits(x):
 while x:v=x&-x;yield v.bit_length()-1;x^=v
pc=int.bit_count
def lift(m,L):return sum(1<<L[i]for i in bits(m))
EX=[]
for m in range(1<<16):
 if pc(m&255)!=pc(m>>8)or pc(m)>4:continue
 if any(pc(t&m)>2-((m>>i)&1)for i,t in enumerate(A)):continue
 if any(pc(A[i]&A[j])>1 for i,j in combinations(bits(m),2)):continue
 EX.append(m)
assert len(EX)==113
def geom(B):
 xx,yy,pv,ep,eq,foot=B;N=27;G=[0]*N
 l0=tuple(range(16));shared=dict(zip(yy,xx));kk=16;l1=[]
 for i in range(16):
  if i in shared:l1.append(shared[i])
  else:l1.append(kk);kk+=1
 assert kk==27
 gg=[l0,l1];sh=sum(1<<i for i in xx)
 for ll in gg:
  for i in range(16):G[ll[i]]|=lift(A[i],ll)
 for i,s in zip([i for i in range(16)if i not in xx],foot):
  for a in bits(s):
   j=l1[a];G[i]|=1<<j;G[j]|=1<<i
 assert all(bool(G[i]>>j&1)==bool(G[j]>>i&1)for i in range(N)for j in range(N))
 pivot=pv[0];core=[sum(1<<v for v in L)for L in gg]
 P=sum(1<<i for i in range(N)if (3*(i==pivot)-(G[i]>>pivot&1)-(1 if pivot<8 else -1)*((1 if i<8 else -1 if i<16 else 0)-(1 if i in l1[:8] else -1 if i in l1[8:] else 0)))==1)
 M=sum(1<<i for i in range(N)if (3*(i==pivot)-(G[i]>>pivot&1)-(1 if pivot<8 else -1)*((1 if i<8 else -1 if i<16 else 0)-(1 if i in l1[:8] else -1 if i in l1[8:] else 0)))==-1)
 assert pc(P)==5 and pc(M)==10 and pc(G[pivot])==8
 hh=[[0 if i in ll else pc(G[i]&S)//2 for i in range(N)]for ll,S in zip(gg,core)]
 H=[sum(1<<i for i in range(N)if h[i]==2)for h in hh]
 Z=[sum(1<<i for i in range(N)if i not in l and h[i]==0)for h,l in zip(hh,gg)]
 pa=list(combinations(range(N),2))
 rhs=[99-N]+[14-pc(g)for g in G]+[2-(G[i]>>j&1)-pc(G[i]&G[j])for i,j in pa]
 for di in range(2):
  rhs += [11-pc(Z[di]),8-pc(H[di])]
  rhs += [3*hh[di][i]-2-pc(g&Z[di])+pc(g&H[di])for i,g in enumerate(G)]
 assert min(rhs[:1+N+len(pa)])>=0
 base=1+N+len(pa); pi={p:i+1+N for i,p in enumerate(pa)}
 ee=[[lift(c,L)for c in EX]for L in gg]
 words=[]
 for u in ee[0]:
  ru=pc(u)//2
  for v in ee[1]:
   if (u^v)&sh:continue
   rv=pc(v)//2;w=u|v
   if ru==2 and w&H[0] or rv==2 and w&H[1]:continue
   if any(pc(g&w)>2-((w>>i)&1)for i,g in enumerate(G)):continue
   p=pc(w&P);m=pc(w&M);z=pc(w&G[pivot]);yp=(w>>pivot)&1
   if yp and (p!=2 or m!=0 or z!=1):continue
   if not yp and (p>2 or m+2-z!=p+2):continue
   arr=[(0,1)]+[(1+i,1)for i in bits(w)]+[(pi[i,j],1)for i,j in combinations(bits(w),2)]
   if any(rhs[i]==0 for i,_ in arr):continue
   for di,h in enumerate((ru,rv)):
    if h==1:continue
    b=base+di*(N+2)
    arr.append((b+(h==2),1));arr += [(b+2+i,1 if h==0 else -1)for i in bits(w)]
   words.append((w,arr))
 return G,words,rhs
from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent
boards=json.loads(subprocess.check_output(['node',str(root/'boards.js')],text=True))
encoded=zlib.decompress(base64.b64decode((root/'prices.b64').read_bytes()))
at=0
def zig():
 global at
 v=0;k=0
 while True:
  b=encoded[at];at+=1;v|=(b&127)<<k
  if b<128:break
  k+=7
 return v//2 if not v&1 else -(v+1)//2
assert len(boards)==72
rhsprice=[];nc=0;nn=[]
for b in boards:
 G,words,rhs=geom(b);assert len(rhs)==437
 ys=[zig()for i in rhs];v=sum(a*y for a,y in zip(rhs,ys));assert v<0
 assert all(sum(ys[i]*s for i,s in arr)>=0 for _,arr in words)
 rhsprice.append(v);nc+=len(words);nn.append(len(words))
assert at==len(encoded)
print('PASS: 72 exact strict integer separators, all',nc,'exterior columns; per board',min(nn),'..',max(nn),'; largest signed RHS',max(rhsprice))
