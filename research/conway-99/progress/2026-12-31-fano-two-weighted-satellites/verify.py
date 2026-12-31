"""Exact finite signed-satellite inventory and Turan peeling. Zhang, Yongxian."""
import os,subprocess,tempfile
from pathlib import Path
from itertools import product
from math import comb
from collections import Counter
def chk(x):
 if not x: raise ValueError('failed exact check')
def tau(n,r):
 if n==0:return 0
 q,b=divmod(n,r);return (r-b)*comb(q,2)+b*comb(q+1,2)
def vtx(i):return tuple((i//7**(5-j))%7 for j in range(6))
def dual(v):return (2*v[1],2*v[0],v[2],v[3],v[4],3*v[5])
def inner(a,b):return sum(x*y for x,y in zip(a,b))%7
def rk(mat):
 a=[[v%7 for v in row] for row in mat];r=0
 for j in range(len(a[0])):
  i=next((i for i in range(r,len(a))if a[i][j]),None)
  if i is None:continue
  a[i],a[r]=a[r],a[i]
  for k in range(r+1,len(a)):
   u=a[k][j]*pow(a[r][j],-1,7)%7
   a[k]=[(x-u*y)%7 for x,y in zip(a[k],a[r])]
  r+=1
 return r
def bitids(m):
 while m:
  b=m&-m;yield b.bit_length()-1;m-=b
def omega(G):
 best=0
 def go(P,k):
  nonlocal best
  best=max(best,k)
  xx=P; seq=[]; colors=[];n=0
  while xx:
   n+=1;q=xx
   while q:
    b=q&-q;q^=b;xx^=b;i=b.bit_length()-1;seq.append(i);colors.append(n);q&=~G[i]
  for i,n in zip(reversed(seq),reversed(colors)):
   if k+n<=best:break
   go(P&G[i],k+1);P^=1<<i
 go((1<<len(G))-1,0);return best
def links(M,val):
 return [sum(1<<j for j,x in enumerate(row)if val(x)) for row in M]
def fibre(M):
 # Only angles 1 and 4 may occur within a one-missed-coordinate group.
 # Four triangles are impossible. Track exact minimum 026 pair cost by size.
 G=links(M,lambda v:v in (1,4));H=links(M,lambda v:v==4);best=[0]
 def go(P,S,n,w):
  if n==len(best):best.append(w)
  else:best[n]=min(best[n],w)
  while P:
   b=P&-P;P-=b;j=b.bit_length()-1;U=P&G[j];a=H[j]&S
   for k in bitids(a):U&=~(H[k]&H[j])
   go(U,S|b,n+1,w+n+a.bit_count())
 go((1<<len(G))-1,0,0,0)
 return best
def convolve(L,R):
 return [min(L[j]+R[i-j]for j in range(max(0,i-len(R)+1),min(i,len(L)-1)+1))for i in range(len(L)+len(R)-1)]
V=[x for a in [1,2,3] for s in product(range(7),repeat=5)for x in [(s[0],a,*s[1:])]if inner(x,dual(x))==0]
# Coorienting by the first hyperbolic coordinate leaves exactly one of +/-x.
ang=(0,1,2,4,4,2,1)
def analyze(zz,digit,dim):
 G=list(map(vtx,zz));n=len(G);DG=list(map(dual,G));assert rk(G)==dim
 r=rk([[inner(v,u)for u in DG]for v in G])
 # These checks avoid any assumption about transitivity on degenerate spans.
 chk(r<=dim<=6 and (r==dim or (n==dim and r==dim-1)))
 h=[];allc=Counter()
 for x in V:
  p=tuple(ang[inner(x,y)] for y in DG)
  if 0 in p:continue
  w=p.count(1)+2*p.count(4);allc[w]+=1
  if w==(2 if n==8 else 1):h.append((x,p))
 c=2 if n==8 else 1
 chk(min(z for z in allc if z>0)==c);sec=min(z for z in allc if z>c)
 if n==8:chk(allc[0]==0)
 q=len(h);M=[[ang[inner(x,dual(y))]for y,p in h]for x,v in h]
 U=[r[:] for r in M]
 for i,(x,a)in enumerate(h):
  for j,(y,b) in enumerate(h[:i]):
   if M[i][j]==4 and any(s==t==4 for s,t in zip(a,b)):U[j][i]=U[i][j]=0
   if M[i][j]==2 and sum(s==t==2 for s,t in zip(a,b))>=n-1:U[j][i]=U[i][j]=0
 b=omega(links(U,lambda v:v==2))
 if q<=65:cap=omega(links(U,lambda v:v!=0))
 else:cap=q
 phi=[0]
 if n<8:
  for i in range(n):
   ids=[j for j,(x,p)in enumerate(h)if p[i]==1]
   phi=convolve(phi,fibre([[M[u][v]for v in ids]for u in ids]))
  cap=min(cap,len(phi)-1)
 else:phi=[0]*(cap+1)
 weights=[max(phi[t],tau(t,b)) for t in range(cap+1)]
 print('anchor',n,digit,dim,r,'low',c,sec,q,'cap',cap,'internal',b,'end',weights[-1])
 return n,c,sec,weights
def main():
 if not __debug__:raise RuntimeError('keep assertions enabled')
 with tempfile.TemporaryDirectory() as w:
  src=Path(__file__).with_name('anchors.cpp');exe=str(Path(w)/'anchors')
  subprocess.run([os.environ.get('CXX','g++'),'-std=c++17','-O3',str(src),'-o',exe],check=True);raw=subprocess.check_output([exe],text=True)
 out=[]
 for l in raw.splitlines():
  n,dim,i,*zz=map(int,l.split());chk(len(zz)==n);out.append(analyze(zz,i,dim))
 classes=sorted(Counter(n for n,c,e,w in out).items());chk(classes==[(4,3),(5,8),(6,11),(7,4),(8,2)]);print('classes',classes)
 D=[tau(n,3)for n in range(47)]
 for s in range(4,9):
  previous=D;D=[]
  for n in range(47):
   best=previous[n]
   if n>=s:
    k=n-s
    for size,c,sec,W in out:
     if size!=s:continue
     for t in range(min(len(W)-1,k)+1):
      best=min(best,c*t+sec*(k-t)+max(D[k],W[t]))
   D.append(best)
  print('cap',s,':',*D)
 chk(D==[0,0,0,0,0,0,0,0,0,2,3,5,6,8,10,12,14,16,18,21,24,27,30,33,36,41,46,51,56,61,65,71,77,84,91,98,104,112,120,129,138,147,155,165,175,186,197]);chk(all(D[n]>=tau(n,6) for n in range(11,47)));chk(all(D[n]>=tau(n,5) for n in range(43,47)));print('PASS all signed stars and global weighted inventory',D[46])
if __name__=='__main__':main()
