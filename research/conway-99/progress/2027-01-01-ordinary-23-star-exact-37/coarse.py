from itertools import combinations_with_replacement
from collections import defaultdict
def b2(a):return a*(a-1)//2
def population(k,j,m,s,bands=(),counts=()):
 cutoff=lambda c:sum(c>=h for h in bands)
 ns=[k-2*j,2*j]
 rhs={'a':4*m,'b':2*m,'c':2*s,**{'p%d'%e:v for e,v in enumerate(ns) if v}}
 if counts:
  assert len(counts)==1+len(bands)and sum(counts)==k
  for g,v in enumerate(counts):rhs['g%d'%g]=v
 # Output (list of ([row id,coefficient], cost for P), dictionary RHS, inequalities subset)
 cols=[];types=set();ineq=set();RID={};MX=min(m,23)
 def add(d,p):
  dd=[]
  for t,x in d.items():
   if x:dd.append((RID.setdefault(t,len(RID)),x))
  cols.append((dd,p))
 for e,N in enumerate(ns):
  if not N:continue
  for a in range(1,MX+1):
   for b in range(a+1):
    for c in range(2,k-e):
     g=cutoff(c)
     if counts and not counts[g]:continue
     x=3*a-b; L=lambda w:b2(w)-max(0,w-(k-j-1));u=min(c,ns[0]-(1-e))
     if c+b>k-1-e or x<c or 3*a>L(c+b) or 3*a-2*b>L(c) or x>u*((k-2-e)//2)+(c-u)*((k-3-e)//2):continue
     ty=e,c;types.add(ty);q,r=divmod(x,c)
     d={'p%d'%e:1,'a':a,'b':b,'c':c,('d',ty):c,('n',ty):x,('r',ty):a-b,('i',ty):2*b}
     if counts:
      d['g%d'%g]=1
      for h,nb in enumerate(counts):
       key=('cap',ty,h);d[key]=-(nb-int(g==h));ineq.add(key)
     add(d,0)
 for tu,tv in combinations_with_replacement(sorted(types),2):
  e,c=tu;f,d=tv
  if e==f and ns[e]<(4 if e else 2):continue
  g,h=cutoff(c),cutoff(d)
  if counts and g==h and counts[g]<2:continue
  mx=(k-2-e-f)//2
  for n in range(1,mx+1):
   for x in range(n+1):
    for y in range(n-x+1):
     r=n-x-y
     if 2*n-x>c-1 or 2*n-y>d-1:continue
     dd=defaultdict(int)
     for ty,i,band in [(tu,x,h),(tv,y,g)]:
      for a,z in [('d',1),('n',n),('r',r),('i',i)]:dd[a,ty]-=z
      if counts:dd['cap',ty,band]+=1
     add(dd,b2(n))
 for a in list(rhs):
  RID.setdefault(a,len(RID))
 RHS=[0]*len(RID)
 for a,v in rhs.items():RHS[RID[a]]=v
 ine={RID[a]for a in ineq if a in RID}
 return cols,RID,RHS,ine
