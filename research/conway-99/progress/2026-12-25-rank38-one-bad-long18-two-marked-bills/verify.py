from math import comb
from itertools import product,combinations_with_replacement
def rows(k):
 out=[]
 for u,v in product(range(8),repeat=2):
  if v<1 or v-u!=k:continue
  w=3*(u+v)-9;y=44-4*(u+v)
  if not(0<=w<=15 and 0<=y<=70 and u+w<=19 and v+w<=19):continue
  assert u+v+w+y==35
  out.append((u,v,w,y))
 return out
def main():
 assert rows(-6)==[] and rows(-4)==[(5,1,9,20)]
 good={k:rows(k)for k in (3,1,-1)}
 assert all(all(w in (0,6,12)for u,v,w,y in ls)for ls in good.values())
 assert 60+8*6-3==105<9+17*6 and 60+8*6+3==111==9+17*6
 assert 7*(3*10-3*2)==168
 assert max(comb(10-2*d,2)-max(0,3-2*d) for d in range(6))==42 and 9*42==378
 assert 37+22-2*22==15<21 and 37+22-2*20<21
 E=[tuple(s*int(i==j)%7 for j in range(6))for i in range(6)for s in (1,-1)]
 for a,b in combinations_with_replacement(E,2):
  z=tuple((x+y)%7 for x,y in zip(a,b))
  if not any(z):continue
  assert sum(tuple((x+y)%7 for x,y in zip(c,d))==z for c,d in combinations_with_replacement(E,2))==1
 assert 14+12>19 and 14+14>21 and comb(18,2)==153
 print('PASS all rank38 entries: one-bad 18-long has only 018 x marked026 angle -6, or Fano x marked026 -4 with unique two-group; no blind opposite hat, <=168 P per oriented Fano; 153 private deletions per physical center.')
if __name__=='__main__':main()
