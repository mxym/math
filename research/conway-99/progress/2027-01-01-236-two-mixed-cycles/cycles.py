from itertools import combinations, permutations
from collections import Counter
from functools import cache
# far marks 0..7; X=0 x, 1,2 leaves, t=3; Y=4 w, 5,6 leaves, u=7; p=root (not in marks)
N=range(8);V=list(combinations(N,2));X={0,1,2,3,4};Y={0,4,5,6,7}
U={tuple(sorted(v)) for v in [(0,4),(0,3),(1,3),(2,3),(4,7),(5,7),(6,7)]}
def forms():
 for lens in [(8,),(4,4),(3,5)]:
  for s in permutations(N):
   off=0;ss=[];ok=True
   for n in lens:
    t=s[off:off+n];off+=n
    if t[0]!=min(t) or t[1]>t[-1]:ok=False;break
    ss.append(t)
   if not ok or lens==(4,4) and ss[0][0]>ss[1][0]:continue
   e=tuple(sorted(tuple(sorted((t[k-1],t[k]))) for t in ss for k in range(len(t))))
   if all(set(v)&X and set(v)&Y for v in e):yield lens,e
def can(e):
 a=list(N);S=[]
 for f in range(8):
  p=list(N)
  if f&1:p[1],p[2]=p[2],p[1]
  if f&2:p[5],p[6]=p[6],p[5]
  if f&4:p=[(v+4)%8 for v in p]
  S.append(tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in e)))
 return min(S)
def domain():
 seen=set()
 for lens,e in forms():
  key=can(e)
  if key in seen:continue
  seen.add(key);yield lens,key
if __name__=='__main__':
 print(Counter((l,(0,4) in e) for l,e in forms()));print(Counter((l,(0,4) in e) for l,e in domain()))

