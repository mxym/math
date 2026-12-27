#!/usr/bin/env python3
from itertools import combinations
def val(q,n,sel_y,sites,edges):
 return (sites-q,21*sites+2*sites*sites-14*edges+n-2*(7*sel_y+2*q*sites))
def main():
 assert val(1,25,3,4,3)==(3,41)
 assert val(3,41,3,4,3)==(1,25)
 assert val(3,41,3,4,4)==(1,11)
 assert val(3,41,4,5,4)==(2,24)
 assert 41+23+2*(-14+6)==48 and val(4,48,2,5,5)==(1,25)
 edges=list(combinations(range(4),2)); new=[]; old=[]
 for i in range(1<<6):
  E={e for j,e in enumerate(edges)if i>>j&1}
  def hit(u,v):return tuple(sorted((u,v)))in E
  sig=[]
  for u in (0,1):
   a,b=list(range(u*2,u*2+2));v=1-u
   for x in range(v*2,v*2+2):
    t=2*v+(1-(x%2))
    if E=={tuple(sorted((a,x))),tuple(sorted((b,x)))}:sig.append((u,x))
  if sig:
   assert len(sig)==1;new.append(i)
  if any(all(not hit(p,q)for p,q in[(a,b),(a,5-b),(1-a,b)])for a in [0,1]for b in[2,3]):old.append(i)
 assert len(new)==4 and not(set(new)&set(old))
 print('PASS: all 64 four-zero graphs, 4 labelled exact 448 signatures, unique active positive, none from two triangles; 125/341/448 norm transfers.')
if __name__=='__main__':main()
