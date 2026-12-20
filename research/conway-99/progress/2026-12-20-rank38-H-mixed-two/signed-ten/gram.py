"""Cache the old four-coordinate Schur data for the two signed blocks, without extra dependencies."""
from anchor_verify import read
from pathlib import Path
from array import array
import sys
def put(o,v):
 p=array('i',v);assert p.itemsize==4
 if sys.byteorder!='little':p.byteswap()
 o.write(p.tobytes())
L,R=read('pair-11.txt');kl,kr=len(L[3]),len(R[3]);data=memoryview(Path('pair-11.gram').read_bytes())
def nxt(n):
 global data
 s=data[:n];data=data[n:];return s
b,lc,rc,ll,rr,lr=nxt(1)[0],nxt(kl),nxt(kr),nxt(kl*kl),nxt(kr*kr),nxt(kl*kr);assert not len(data)
maps=[{sum(1<<x for x in t):j for j,t in enumerate(S[3])}for S in (L,R)]
for cid in (0,29):
 v=iter(map(int,Path('sign5-%d.txt'%cid).read_text().split()));[next(v)for _ in range(36*37)];c=[]
 for _ in range(2):
  for i in range(next(v)):
   raw,m=next(v),next(v);k,j=maps[0][m%2**18],maps[1][m>>18]
   h=[sum(w[q]for q in L[3][k])%7 for w in L[1]]+[sum(R[1][1][q]for q in R[3][j])%7]
   c.append((raw,k,j,h,lc[k]+rc[j]))
 with open('fivegram-%d.bin'%cid,'wb')as o:
  put(o,[len(c)])
  for r,k,j,h,p in c:put(o,[r]+h)
  for i,(_,k,j,_,p)in enumerate(c):
   o.write(bytes(((4 if i!=u else 0)-b-p-v-ll[k*kl+s]-rr[j*kr+t]-lr[k*kr+t]-lr[s*kr+j])%7 for u,(_,s,t,_,v)in enumerate(c)))
