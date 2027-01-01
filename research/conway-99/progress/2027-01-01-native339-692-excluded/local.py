from itertools import product,combinations
from collections import Counter
from pathlib import Path
import json,sys,time
bits=lambda m:[i for i in range(m.bit_length())if m>>i&1]
def adds(g,p,q):
 g[p]|=1<<q;g[q]|=1<<p
def ext(g):
 # All pairs have complete residual counts by distance on K. Split the two colors of singles.
 e={0:39}
 for i in range(6):e[1<<i]=4
 for i,j in combinations(range(6),2):e[(1<<i)|(1<<j)]=1+int((i-j)%6==3)
 def colors(r):
  k=r.bit_count()
  if k==0:return (0,0)
  if k==2:return (-1,-1)
  i=r.bit_length()-1;return (-1,0) if i%2==0 else (0,-1)
 Y=[(1,0)if i%2==0 else (0,1)for i in range(6)]+[(0,-1)if i%2==0 else(-1,0)for i in range(6)for _ in range(2)]
 D={}
 for r,q in e.items():
  ds=[]
  for h in product(*[(0,) if r>>i&1 else(0,1<<(6+2*i),1<<(7+2*i))for i in range(6)]):
   m=r+sum(h)
   if any((m&t).bit_count()+(m>>i&1)>2 for i,t in enumerate(g)):continue
   # shifted triangle fields: adjacent positive pair must be a complete literal triangle (T=0).
   # use every implied triangle of each sign. Check that already fixed positive by 2 existing roots.
   w=colors(r);w=w[0]-w[1]
   good=True
   for i in range(6):
    sg=(-1)**i;tri=(1<<i)|(3<<(6+2*i));field=[((3 if tri>>v&1 else 0)-(tri&g[v]).bit_count()-sg*(Y[v][0]-Y[v][1]))for v in range(18)]
    z=-(m&tri).bit_count()-sg*w
    if z>=1:
     if z>1 or sum(a==1 for a in field)>=3:good=False;break
     pos=[v for v,a in enumerate(field)if a==1]
     ed=any(g[a]>>b&1 for a,b in combinations(pos,2))
     if ed and not all(m>>v&1 for v in pos):good=False;break
     if not ed and len(pos)>=2 and any(m>>v&1 for v in pos):good=False;break
    if z<=-2 and (sum(x==1 for x in field)>=3 or any(x<=-2 for x in field)):good=False;break
   if good:ds.append(m)
  D[r]=ds
 return e,D,Y,colors
def system(g,e,D,Y,colors):
 nr=len(e);rts=sorted(e);n=18;pairs=list(combinations(range(n),2));B=[]
 for r in rts:B.append(e[r])
 B.extend(14-t.bit_count()for t in g)
 B.extend(2-(g[i]>>j&1)-(g[i]&g[j]).bit_count()for i,j in pairs)
 for i in range(n):
  for side in (0,1):B.append(-4*Y[i][side]-6-sum(Y[j][side]for j in bits(g[i])))
 cols=[]
 for j,r in enumerate(rts):
  v=colors(r)
  for m in D[r]:
   h=[(j,1)]+[(nr+i,1)for i in bits(m)]+[(nr+n+l,1) for l,(a,b)in enumerate(pairs)if m>>a&1 and m>>b&1]
   h.extend((nr+n+len(pairs)+2*i+s,v[s])for i in bits(m)for s in (0,1)if v[s]);cols.append(h)
 return B,cols
