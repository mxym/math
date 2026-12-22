"""
# Shared-edge angle-two dark-hexagon pair: full 26-site first screen

Scope: two true 121 markings on the different edges cu and cv of one physical triangle c,u,v, with centered vectors oriented to inner product +8 (angle two), and dark six-cycles sharing exactly two aligned sites x positive and y negative. This note covers the case x adjacent y. A previous, different proof rules out common antipodes. The common-main-endpoint reduction giving intersection at most two applies under no true 018/024/026/228/230. The present common-neighbor screen adds no modular-rank hypothesis. It does not remove all shared-edge cases.

The signed rooted star description and its three possible first 121 fields are those of the published c10529570da68fc435aebf301e8dd86ae82869b0 common-endpoint cover. Label the root 0 and its 14 tips 1 through 14, in pairs 1/2, 3/4, etc.; the remaining labels are the 84 nonmate tip pairs, in lexicographic order. This is a bijection since distinct nonmate tips already have c as one of two common neighbors, while a mate pair has only c. With the two centers on the first axis, each has an opposite pair of signs on every other axis; the two signs separately pair the six nonmain axes, giving 15 matchings in either sign. Up to reversal there are 32 orientations and thus 7,200 possible second centers. The code instantiates all 7,200 for each of the three first representatives, finds their complete fixed-first relabelling orbits, and tests inner product and actual overlap. No single chosen P/R pair stands for the others without an explicit symmetry.

At a given P/R star each old dark cycle is K3,3 minus one perfect matching between its opposite signs. Requiring the physical edge xy present leaves four missing matchings per cycle. The cap w of xy cannot be a root of c,u,v or adjacent to one: an active private has precisely one opposite dark neighbor, whereas w sees both signs. It cannot be an old dark on either induced C6 (no triangle). In c coordinates w is a tip pair off the main axis; neither tip can be a c parent of x or y, since such a tip would be another common neighbor of the edge wx or wy. This gives a finite necessary list of 16 or 17 w values for each representative. The present check ONLY uses the edges from w to x,y already forced, and no inferred w to noncommon-dark edges.

Form the 26 vertices consisting of the 15-site c star, the ten darks in the union, and w. Insert the literal c-star edges, all known tip pairs for these eleven far sites, both specified hexagon edge sets, and the two edges wx,wy. For every pair a,b, let M be their common neighbors in this **forced** subgraph. If |M|>2−[ab forced], there is no extension to an SRG(99,14,1,2). This is true even when ab is unspecified: the permitted threshold of 2 can only decrease when ab is eventually added. The witness records name a,b, permitted upper bound and the complete forced set M. The ten original P/R representative families have 2,640 subsequent phase-plus-cap labels; these are not the number of all original c-star labels before the preceding symmetry quotient.

The verifier directly tests each of those 2,640 labels. It separately groups them under signed permutations of the six nonmain axes (preserving both given centers, or exchanging them via u↔v; simultaneous sign reversal allowed). It verifies every orbit explicitly, including equality of the decision before counting its representative. It does not claim the resulting representatives are globally nonisomorphic if the labels of the initial pair or the root c are forgotten.

Run with Python ≥3.10, standard library only:
    python3 verify.py
    python3 verify.py --witnesses
Expected totals: 2,640 labels, 1,035 rejected; 1,108 representatives, 431 rejected. 1,605 labels / 677 representatives remain **unexcluded by this screen**, not graphs. Expected SHA256 for the canonical JSON of every first witness (including empty rows) is 74cd2d0e26e285d1e9b55f214f5cfc27361191cb7383f679060790eadca60e29. Both counting methods were verified. The separate two-star row tests are not used to claim this entire first screen or any later-stage exclusion.
Independent complete replay passed all expected totals, with standard-library integer checks only.
"""
#!/usr/bin/env python3
"""Exhaustive fixed-star phase/cap coverage, with a literal local contradiction on every rejected label. Standard library only."""
import itertools as it,collections as co,hashlib,json,sys
U=range(14);S=[(a,b)for a,b in it.combinations(U,2)if a//2!=b//2];PI={e:i+15 for i,e in enumerate(S)}
def match(t):
 if not t:yield ();return
 for j in range(1,len(t)):
  for p in match(t[1:j]+t[j+1:]):yield((t[0],t[j]),)+p
def make(u,flags,m,n):
 # flags[h]=sign at tip 2h. Zero on active axis.
 H=u//2;J=[h for h in range(7)if h!=H];c=[0]*99;T=[2*h for h in J];s=[0]*14
 for h in J:s[2*h]=flags[h];s[2*h+1]=-flags[h]
 c[1:15]=s
 pin=lambda a,b:PI[min(a,b),max(a,b)]
 for t in U:
  if t//2!=H:c[pin(u,t)]=-s[t]
 for k,M in ((1,m),(-1,n)):
  for a,b in M:
   ta=2*a+int(flags[a]!=k);tb=2*b+int(flags[b]!=k)
   c[pin(ta,tb)]=-2*k
 return tuple(c)
def fields(u):
 J=[h for h in range(7)if h!=u//2];mats=list(match(J));assert len(mats)==15
 for sgn in it.product((1,-1),repeat=5):
  flags=[0]*7
  for h,s in zip(J,(1,)+sgn):flags[h]=s
  for m,n in it.product(mats,repeat=2):yield make(u,flags,m,n),(u,tuple(flags),m,n)
def first(t):
 flags=(0,1,1,1,1,1,1);m=((1,2),(3,4),(5,6));n=[m,((1,2),(3,5),(4,6)),((1,3),(2,5),(4,6))][t]
 return make(0,flags,m,n),(0,flags,m,n)
def gram(c,d):return sum(a*b for a,b in zip(c,d))

def neg(z):return tuple(-a for a in z)
def tip_group(P,PP,sw):
 # P -> PP (possibly sign reversed); P assigns opposite unit signs on every nonmain mate axis.
 for sg in (1,-1):
  for perm in it.permutations(range(1,7)):
   tip=[sw,1-sw]
   for i,j in enumerate(perm,1):
    flip=int(P[1+2*i]!=sg*PP[1+2*j]);tip.extend((2*j+flip,2*j+1-flip))
   T=(0,)+tuple(1+a for a in tip)+tuple(PI[tuple(sorted((tip[a],tip[b])))]for a,b in S)
   if all(P[i]==sg*PP[k]for i,k in enumerate(T)):yield T,sg
def option(P,x,y):
 a=[i for i,z in enumerate(P)if z==2];b=[i for i,z in enumerate(P)if z==-2];out=[]
 for p in it.permutations(b):
  ee=frozenset(tuple(sorted((i,j)))for k,i in enumerate(a)for j in b if p[k]!=j)
  if tuple(sorted((x,y)))in ee:out.append(ee)
 assert len(out)==4;return out
def codes(P,R,ph,w,hh):
 D=sorted(i for i in range(99)if abs(P[i])==2 or abs(R[i])==2);A=list(range(15))+D+[w];ix={j:i for i,j in enumerate(A)};L=[0]*len(A)
 def ed(a,b):
  i,j=ix[a],ix[b];L[i]|=1<<j;L[j]|=1<<i
 for t in U:
  ed(0,t+1);ed(1+t,1+(t^1))
 for a in D+[w]:
  for t in S[a-15]:ed(a,t+1)
 for e in ph:
  for a,b in e:ed(a,b)
 for k in hh:ed(w,k)
 for i,j in it.combinations(range(len(A)),2):
  M=L[i]&L[j];req=2-((L[i]>>j)&1)
  if M.bit_count()>req:return (A[i],A[j],req,tuple(A[k]for k in range(len(A))if M>>k&1))
 return ()
f=[x for x,_ in fields(1)];lookup={v:i for i,v in enumerate(f)};assert len(f)==len(lookup)==7200
expected=[[1591,1592],[1576,1577,1607,1638,1641],[1579,1580,1610]]
def getfirst(t):
 P=first(t)[0];gp=[T for T,sg in tip_group(P,P,0)];seen=set();keep=[]
 for i,r in enumerate(f):
  if i in seen:continue
  orb=set()
  for T in gp:
   v=tuple(r[k]for k in T);orb.add(lookup[v if v[3]>0 else neg(v)])
  seen.update(orb)
  h=[j for j in range(99)if abs(P[j])==abs(r[j])==2];g=gram(P,r)
  if len(h)!=2 or abs(g)!=8:continue
  R=r if g>0 else neg(r)
  if any(P[j]!=R[j]for j in h)or P[h[0]]==P[h[1]]:continue
  keep.append(i)
 assert keep==expected[t] and len(seen)==7200
 return P,keep
def work(t,P,ii,report):
 R=f[ii]if gram(P,f[ii])>0 else neg(f[ii]);h=[i for i in range(99)if abs(P[i])==abs(R[i])==2];x=next(i for i in h if P[i]>0);y=next(i for i in h if P[i]<0)
 ts=list(it.product(option(P,x,y),option(R,x,y)));ti={z:i for i,z in enumerate(ts)}
 parents=set(S[x-15]+S[y-15]);ws=[i for i,(a,b)in enumerate(S,15)if min(a,b)>=2 and not({a,b}&parents) and abs(P[i])!=2 and abs(R[i])!=2]
 chk={(i,w):codes(P,R,z,w,h)for i,z in enumerate(ts)for w in ws}
 group=[]
 for sw in (0,1):
  PP,RR=(R,P)if sw else(P,R)
  for T,sg in tip_group(P,PP,sw):
   if all(R[j]==sg*RR[k]for j,k in enumerate(T)):group.append((T,sw))
 def transform(g,T):return frozenset(tuple(sorted((T[a],T[b])))for a,b in g)
 action=[]
 for T,sw in group:
  shift=[]
  for z in ts:
   a,b=z[::-1]if sw else z;shift.append(ti[(transform(a,T),transform(b,T))])
  action.append((shift,T))
 dom=set(chk);reps=[]
 while dom:
  i,w=min(dom);orb={(p[i],T[w])for p,T in action};assert orb<=dom
  assert {bool(chk[s])for s in orb}=={bool(chk[i,w])};dom-=orb
  reps.append((i,w,len(orb),bool(chk[i,w])))
 count=(len(chk),sum(map(bool,chk.values())),len(reps),sum(v[3]for v in reps));print('case',t,ii,count,flush=True)
 for (i,w),W in sorted(chk.items()):report.append((t,ii,i,w,W))
 return count
def main():
 sums=[0]*4;report=[]
 for t in range(3):
  P,indices=getfirst(t)
  for ii in indices:
   ct=work(t,P,ii,report);sums=[a+b for a,b in zip(sums,ct)]
 assert sums==[2640,1035,1108,431]
 raw=json.dumps(report,separators=(',',':')).encode()
 print('all labelled/excluded/representatives/excluded',sums,'unexcluded',sums[0]-sums[1],sums[2]-sums[3],'sha256',hashlib.sha256(raw).hexdigest())
 if '--witnesses'in sys.argv:
  for rec in report:
   if rec[-1]:print(*rec)
if __name__=='__main__':main()
