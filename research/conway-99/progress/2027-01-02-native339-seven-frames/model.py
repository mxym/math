import itertools
from itertools import product,combinations
from collections import Counter
from pathlib import Path
import json,sys,time
bits=lambda m:[i for i in range(m.bit_length())if m>>i&1]
def adds(g,p,q):
 g[p]|=1<<q;g[q]|=1<<p
def frames():
 pairs=[(i,j)for i in [0,2,4]for j in [1,3,5]]
 flip=list(range(64)); possible=[[0,1,2,4,8,9,6] for i in pairs]
 def fc(mask,i,j,f):
  return sum(1<<((a^(f>>i&1))*2+(b^(f>>j&1)))for a,b in product((0,1),repeat=2) if mask>>(2*a+b)&1)
 lookup=[[[fc(m,i,j,f)for f in flip]for m in range(16)]for i,j in pairs]
 g=[0]*18
 for i in range(6):
  adds(g,i,(i+1)%6);adds(g,i,6+2*i);adds(g,i,7+2*i);adds(g,6+2*i,7+2*i)
 def rec(k,stab,g,L):
  if k==9:
   for s in range(6):
    # Number of actual negative vertices not contacting each + triangle/vice versa is at most three.
    # In the nine known opposite tips/roots this consumes the following lower bound.
    if sum(3-(int((i-j)%6!=3)+m.bit_count()) for (i,j),m in zip(pairs,L)if s in (i,j))>3:return
   yield L,g;return
  i,j=pairs[k];adj=(i-j)%6!=3
  for m in ((1,2,4,8,6,9) if adj else (0,6,9)):
   if any(lookup[k][m][f]<m for f in stab):continue
   gg=g.copy()
   for a,b in product(range(2),repeat=2):
    if m>>(2*a+b)&1:adds(gg,6+2*i+a,6+2*j+b)
   if any((gg[a]&gg[b]).bit_count()+(gg[a]>>b&1)>2 for a in range(6,18)for b in range(a)):continue
   yield from rec(k+1,[f for f in stab if lookup[k][m][f]==m],gg,L+[m])
 yield from rec(0,flip,g,[])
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
 nr=len(e);rts=sorted(e);n=len(g);pairs=list(combinations(range(n),2));B=[]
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

def narrow(g,e,D,Y,colors):
 # residual common-neighbor counts of a named exception and opposite-side field positive after all 18 named sites
 for a in range(6,18):
  i=(a-6)//2;s=1-(i%2)  # even root -> its exception is negative in G' (side 1)
  opp=[z for z in range(6)if Y[z][s]==1];req=[2-(g[z]&g[a]).bit_count()-(g[z]>>a&1)for z in opp]
  if any(v not in(0,1)for v in req):return False
  f=sum(1<<z for z,v in zip(opp,req)if v)
  if not f or f.bit_count()>2:return False
  om=sum(1<<z for z in opp)
  assert Y[a][s]==-1 and sum(Y[j][s]==-1 for j in bits(g[a]))==1
  # Exactly one new negative neighbor. It must supply all remaining common neighbors with opp.
  # Any zero neighbor of any such opp root is already named; other positive neighbors do not occur.
  poss=[r for r in e if colors(r)[s]==-1 and r&om==f]
  for r in e:
   if colors(r)[s]==-1 and r not in poss:D[r]=[m for m in D[r]if not m>>a&1]
  if len(poss)==1 and e[poss[0]]==1:D[poss[0]]=[m for m in D[poss[0]] if m>>a&1]
 return True

def promote(g,e,D,Y,colors,r,m):
 n=len(g);go=[h+((m>>a&1)<<n) for a,h in enumerate(g)]+[m]
 if any(h.bit_count()>14 for h in go):return None
 if any((go[i]&go[j]).bit_count()+(go[i]>>j&1)>2 for i,j in itertools.combinations(range(n+1),2)):return None
 if any((m>>a&1) and (h&m).bit_count()>1 for a,h in enumerate(g)):raise ValueError('invalid sheet')
 ep=e.copy();ep[r]-=1
 if not ep[r]:del ep[r]
 ee=1<<n
 Yp=Y+[colors(r)]
 # Check the six original triangle translates also at the newly named station and exterior contacts.
 f=[]
 for i in range(6):
  tri=(1<<i)|(3<<(6+2*i));sg=(-1)**i
  field=[(3 if tri>>v&1 else 0)-(tri&go[v]).bit_count()-sg*(Yp[v][0]-Yp[v][1])for v in range(n+1)]
  pp=[v for v,y in enumerate(field)if y==1];nn=sum(y<=-2 for y in field)
  pairs=sum(go[u]>>v&1 for u,v in itertools.combinations(pp,2))
  if len(pp)>3 or (len(pp)==3 and pairs not in(0,3)) or (pairs and nn) or (nn and len(pp)>2) or nn>=2:return None
  f.append((tri,sg,pp,nn,pairs))
 def ok(v,co):
  for tri,sg,p,nn,pairs in f:
   val=-(v&tri).bit_count()-sg*(co[0]-co[1])
   if val>=1:
    if len(p)>=3 or nn and (len(p)>=2 or any(v>>u&1 for u in p)):return False
    if pairs and not all(v>>u&1 for u in p):return False
    if not pairs and len(p)>=2 and any(v>>u&1 for u in p):return False
   if val<=-2 and (nn or len(p)>2 or pairs):return False
  return True
 sat=[(1<<i)|(1<<j) for i,j in itertools.combinations(range(n+1),2) if (go[i]&go[j]).bit_count()+(go[i]>>j&1)==2]
 Dp={}
 for rr in ep:
  co=colors(rr);vs=[]
  for v in D[rr]:
   common=(v&m).bit_count()
   if common<=2 and ok(v,co):vs.append(v)
   if common<=1 and all((v&g[i]).bit_count()+(v>>i&1)<2 for i in bits(m)) and ok(v|ee,co):vs.append(v|ee)
  Dp[rr]=[v for v in vs if not any(v&a==a for a in sat)]
 return go,ep,Dp,Yp,colors
