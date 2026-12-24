"""Pure Python, integer counted orbit rows and rational arithmetic only. No optimizer."""
from fractions import Fraction as F
from collections import defaultdict,Counter
from itertools import product,permutations
from array import array
import json,sys

cert=[[["rule"],108510534178],[["orth2"],1743920914345],[["s",0,0,[0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,-2,-2,-2,-2,-2,-2,-2,-4]],67903811808],[["s",0,1,[0,0,0,0,0,0,0,0,0,-4,-4,-4,-4,-4,-4,-4,2,2,2,2,2,2,2]],1805060162448],[["s",0,0,[0,1,0,0,0,0,0,-1,0,0,-1,-3,-3,3,3,1,0,4,0,0,0,0,-4,0]],940109535401],[["s",1,0,[0,0,0,0,0,0,0,-4,2,-2,2,-2,4,0,0,0,1,-1,0,0,0,1,-1,0,0,1,-1,0]],548336949704],[["s",0,0,[0,-4,0,0,-1,1,0,4,0,0,1,1,-1,1,-1,-1,0,0,0,0,0,0,0,0]],994920147701],[["s",1,0,[0,0,0,0,0,0,0,-10,-10,-10,-10,-10,-10,1,0,0,0,0,0,0,4,-1,-1,-1,-1,-1,-1,0]],964002811175],[["s",1,0,[0,0,0,0,0,0,0,10,-7,3,-3,7,-10,0,-1,0,-1,1,0,1,0,-1,1,0,0,-1,1,0]],236047718419],[["s",3,0,[0,0,0,0,0,0,0,0,0,7,-7,-7,7,0,0,-10,-1,0,1,1,0,-10,-1,0]],1640167621544],[["e",1,[[6,1],[16,-1]]],303567572334],[["e",1,[[7,1],[17,-1]]],1997953188209],[["e",1,[[8,1],[18,-1]]],325951132701],[["e",1,[[9,1],[19,-1]]],2020336748576],[["e",1,[[12,1],[40,-1]]],615666155295],[["e",1,[[13,1],[41,-1]]],444961946196],[["e",1,[[14,1],[42,-1]]],570899034561],[["e",1,[[7,-18816],[12,18816]]],1756559403932],[["e",1,[[8,-18816],[14,18816]]],1846093645399],[["e",1,[[9,-18816],[30,18816]]],484112217103],[["e",1,[[27,-18816],[48,18816]]],757469688730],[["e",1,[[27,-18816],[37,18816]]],188800123204],[["e",1,[[32,-16128],[43,16128]]],1073183081009],[["e",1,[[33,-18816],[44,18816]]],364281115979],[["e",1,[[1,336],[20,384],[54,336],[56,-38]]],115148634615],[["e",1,[[15,16128],[16,18816],[17,18816],[18,18816],[19,18816],[20,-14208],[21,384],[22,384],[23,384],[24,384],[25,384],[26,32256],[27,18816],[28,18816],[29,18816],[30,18816],[31,18816],[32,16128],[33,18816],[34,18816],[35,18816],[36,18816],[37,18816]]],1991917989351],[["e",1,[[38,18816],[39,18816],[40,18816],[41,14112],[42,18816],[43,16128],[44,18816],[45,18816],[46,18816],[47,18816],[48,18816],[49,336],[50,16128],[51,14112],[52,18816],[53,14112],[54,-12432],[55,16128]]],593282594928],[["e",-1,[[2,-18816],[39,18816]]],593282594928],[["e",-1,[[3,-18816],[38,18816]]],593282594928],[["e",-1,[[4,-16128],[15,16128]]],995958994676],[["e",-1,[[6,-18816],[31,18816]]],2949426135380],[["e",-1,[[7,-18816],[36,18816]]],942941936545],[["e",-1,[[7,-18816],[47,18816]]],374272371018],[["e",-1,[[8,-18816],[35,18816]]],2659711112786],[["e",-1,[[8,-18816],[46,18816]]],2091041547259],[["e",-1,[[13,-14112],[53,14112]]],521872482199],[["e",-1,[[28,-18816],[45,18816]]],390774918653],[["e",-1,[[28,-18816],[34,18816]]],959444484180],[["e",-1,[[32,-16128],[55,16128]]],1658935105852],[["e",-1,[[33,-18816],[52,18816]]],159892666431],[["e",-1,[[0,14112],[1,-12432],[2,18816],[3,18816],[4,16128],[5,16128],[6,18816],[7,18816],[8,18816],[9,18816],[10,18816],[11,18816],[12,18816],[13,14112],[14,18816]]],2394609119593]]
n=39
mu={0:7,1:-3,3:5}
X=[(a,v)for a in (0,1,3)for v in product(range(7),repeat=4)
   if any(v) and (a*a+sum(i*i for i in v))%7==1]
assert len(X)==1056
N=len(X);root={a:next(i for i,x in enumerate(X)if x[0]==a)for a in mu}
first=[];counts=Counter();ca=[a for a,v in X]
for a,v in X:
 mult={tuple(t*k%7 for k in v):t for t in range(1,7)}
 i,j,k,l=v;r=array("H")
 for b,y in X:
  g=(i*y[0]+j*y[1]+k*y[2]+l*y[3])%7
  c=((a*4+b)*7+g)*8+mult.get(y,7)
  r.append(c)
 counts.update(r);first.append(r)
keys=sorted(counts);idx={k:i for i,k in enumerate(keys)}
C=[bytes(idx[c]for c in row) for row in first];del first
assert len(keys)==73
V=[]
def enc(a,b,g,t):return ((a*4+b)*7+g)*8+t
def dec(c):
 t=c%8;g=c//8%7;q=c//56;return q//4,q%4,g,t
for j,key in enumerate(keys):
 a,b,g,t=dec(key);h=(a*b+g)%7;diag=a==b and t==1
 if h in (2,5) or a==b==0 and t==6:continue
 for s in ([25] if diag else {0:[-7]if a==b==0 else [-7,7],1:[-3],3:[5],4:[-5],6:[3]}[h]):
  if not diag and mu[a]*mu[b]*s<0 and sorted((abs(mu[a]),abs(mu[b]),abs(s))) in ([3,7,7],[5,5,7]):continue
  V.append((j,a,b,s,diag,g,t))
L=len(V)+1;assert L==57
zero=lambda:[0]*L
ind={(j,s):i for i,(j,a,b,s,diag,g,t) in enumerate(V)}
did={a:ind[C[r][r],25]for a,r in root.items()}
sizes=Counter(ca)
def neg(t):return tuple(-x for x in t)
eq=set()
def add(w):eq.add(tuple(w));eq.add(neg(w))
T=defaultdict(dict)
for i,(j,a,b,s,diag,g,t)in enumerate(V):
 jr=idx[enc(b,a,g,pow(t,-1,7)if t!=7 else 7)]
 line=zero();line[i]+=1;line[ind[jr,s]]-=1;add(line)
 if diag:continue
 ab=(abs(mu[a]),abs(mu[b]),abs(s));z=T[tuple(sorted(ab)),(mu[a]*mu[b]*s>0)]
 z.setdefault(ab,zero())[i]+=counts[keys[j]]
for (ab,sign),d in T.items():
 vec=[d.get(p,zero())for p in set(permutations(ab))]
 for u in vec:
  for v in vec:add([p-q for p,q in zip(u,v)])
w=zero()
for a in mu:w[did[a]]+=sizes[a]
w[-1]=1-n;add(w)
for a in mu:
 w=zero();w[did[a]]=-(n-2)*sizes[a]
 for i,(j,t,b,s,diag,g,r)in enumerate(V):
  if a==t and not diag:w[i]+=counts[keys[j]]
 add(w)
# For any fixed test line of type a, precompute pair orbits in its two shell buckets.
from functools import lru_cache
@lru_cache(None)
def tables(a):
 r=root[a];get={e:i for i,e in enumerate(sorted(set(C[r])))};z=[get[e]for e in C[r]]
 sizes=Counter(z);dom={v:t for v,t in zip(z,ca)}
 cc=[Counter()for j in keys]
 for i,row in enumerate(C):
  u=z[i]
  for j,v in zip(row,z):cc[j][u,v]+=1
 return cc,sizes,dom
def price(a,kind,f):
 cc,nn,dom=tables(a);assert len(f)==len(nn)+(kind==0)
 val=[sum(k*f[u]*f[v] for (u,v),k in hist.items()) for hist in cc]
 row=zero()
 for i,(j,t,b,s,diag,g,r)in enumerate(V):
  d=25*s-mu[t]*mu[b]
  row[i]+=val[j]*(1 if kind==0 else d if kind==1 else 42*d*d-(625-mu[t]**2)*(625-mu[b]**2))
 if kind==0:
  c=f[-1];row[-1]=c*c
  for u,count in nn.items():row[did[dom[u]]]+=2*c*count*f[u]
 else:assert kind in (1,2)
 return row
total=[F(0)]*L
for prop,h in cert:
 assert h>0
 if prop[0]=='s':z=price(*prop[1:])
 elif prop==['rule']:
  z=zero();z[did[1]]=12*sizes[1]
  for i,(j,a,b,s,diag,g,r)in enumerate(V):
   if a==b==1 and not diag and g==0:z[i]-=(1+(r!=7))*counts[keys[j]]
 elif prop==['orth2']:z=zero();z[-1]=2;z[did[0]]=-sizes[0]
 else:
  assert prop[0]=='e'
  s,w=prop[1:];assert s in (-1,1)
  z=zero()
  for k,val in w:z[k]=val
  assert tuple(z) in eq
  z=[x*s for x in z]
 d=max(abs(t)for t in z);assert d
 total=[p+F(h*zj,d)for p,zj in zip(total,z)]
bound=total[-1]+sum(max(0,x)for x in total[:-1])
assert bound< -999999900
print("PASS: 1056 rooted oriented neighbors, 73 orbitals, 56 unknown signed probabilities; all nonnegative or exact rows including the high-population orthogonal-degree cap, bound <", -999999900)
