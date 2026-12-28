from itertools import combinations
from pathlib import Path
import sys
def sign_psd(A):
 """Fraction-free symmetric Schur elimination; only positive pivots are divided out."""
 n=len(A); b=[[(27*(i==j)+1-9*(x>>j&1)) for j in range(n)] for i,x in enumerate(A)]
 den=1
 for j in range(n):
  a=b[j];v=a[j]
  if v<0:return False
  if not v:
   if any(a[j+1:]):return False
   continue
  for i in range(j+1,n):
   bi=b[i];c=a[i]
   for k in range(i,n):
    y=(v*bi[k]-c*a[k])
    # Bareiss division is exact, including after a skipped zero Schur row.
    bi[k],r=divmod(y,den);assert not r
  den=v
 return True
def last(A):
 n=43; pc=int.bit_count
 bs=lambda m:[i for i in range(n) if m>>i&1];bt=lambda i:1<<i
 p,t=sorted(i for i in range(n)if pc(A[i])==14)
 cap,=bs(A[p]&A[t]); P=bs(A[p]&~(bt(cap)|bt(t)));T=bs(A[t]&~(bt(cap)|bt(p)));X=bs(((1<<43)-1)&~(A[p]|A[t]|bt(p)|bt(t)))
 assert len(P)==len(T)==12 and len(X)==16 and (p,t,cap)==(0,12,42)
 G=[[14-pc(a)if i==j else 2-(a>>j&1)-pc(a&A[j])for j in range(n)]for i,a in enumerate(A)]
 assert G[6][8]==1
 rr=[
 [0,-1,-1,-1,-1,-1,-1,-1,1,1,1,1,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
 [0,1,0,1,0,1,0,0,0,-1,0,-1,0,0,-1,0,-1,-1,-1,0,-1,1,1,1,1,0,-1,-1,-1,-1,-1,1,1,1,1,1,0,0,0,0,0,0,0],
 [0,-1,-1,-1,-1,-1,0,-1,1,1,1,1,0,1,1,0,0,0,1,0,0,0,-1,0,0,0,-1,-1,-1,-1,-1,1,1,1,1,1,0,0,0,0,0,0,0]]
 assert all(len(r)==43 for r in rr)
 rs=[r for r in rr if not any(sum(x*y for x,y in zip(row,r))for row in G)]
 assert len(rs)>=2
 req=bt(6)|bt(8);ban=[sum(bt(j)for j in range(n)if j!=i and G[i][j]==0)for i in range(n)]
 may=~(ban[6]|ban[8]); X=[v for v in X if may>>v&1];P=[v for v in P if may>>v&1];T=[v for v in T if may>>v&1]
 assert (len(P),len(T),len(X))==(7,8,7)
 geo=live=0
 for h in range(2):
  if h and not may>>cap&1:continue
  for a in combinations(P,2-h):
   for b in combinations(T,2-h):
    base=a+b+((cap,)if h else())
    for k in range(len(X)+1):
     for ext in combinations(X,k):
      u=base+ext; z=sum(bt(i) for i in u)
      if req&z!=req or any(z&ban[i]for i in u):continue
      if any(pc(z&A[i])>2-((z>>i)&1)for i in range(n)):continue
      geo+=1
      if all(not sum(r[i]for i in u)for r in rs):live+=1
 assert (geo,live)==(87,0),(geo,live)
 return geo
def main():
 neg=pos=0;seen={}
 paths=[Path(p) for p in sys.argv[1:]] or sorted(Path('.').glob('boards-*.out'))
 if not paths:raise SystemExit("supply the output of the enumeration")
 for f in paths:
  for s in f.open():
   u=s.split();assert u[0]=='B' and len(u)==44;a=tuple(map(int,u[1:]))
   if a not in seen:seen[a]=sign_psd(a)
   if seen[a]:last(a);pos+=1
   else:neg+=1
 print("exact final:",neg,pos,"distinct adjacency matrices",len(seen))
 assert (neg,pos)==(3742,2)
if __name__=='__main__':main()

