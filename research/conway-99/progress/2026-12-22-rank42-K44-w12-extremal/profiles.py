from itertools import combinations, permutations, product
from collections import Counter, defaultdict
from math import comb,lcm
from functools import lru_cache
from pathlib import Path
import json, sys

T=tuple((1<<i)|(1<<j) for i,j in combinations(range(8),2)); Id={s:i for i,s in enumerate(T)}
VA=tuple(i for i,t in enumerate(T) if t<16)
VB=tuple(i for i,t in enumerate(T) if not(t&15))
WW=tuple(Id[(1<<a)|(16<<b)] for a in range(4) for b in range(4))
Wc={u:i for i,u in enumerate(WW)}
S=tuple(0 if i in VA else 1 if i in VB else 2 for i in range(28))
vol=tuple(1 if i in Wc else 5 for i in range(28))
F=tuple(a|b for a in T if a<16 for b in T if not(b&15))
FI=tuple(tuple(i for i,t in enumerate(T) if t&f==t) for f in F)
FZ={q:tuple(inds for f,inds in zip(F,FI) if q==0 or (f&q).bit_count()==1) for q in (0,*T)}
@lru_cache(None)
def kcomp(d,edges):
 if not edges:return ((),) if not any(d) else ()
 u,v=edges[0];out=[]
 for m in range(min(d[u],d[v])+1):
  dd=list(d);dd[u]-=m;dd[v]-=m
  out+=((m,)+x for x in kcomp(tuple(dd),edges[1:]))
 return tuple(out)
@lru_cache(None)
def link(words):
 if not words:return True
 a=words[0];seen=set()
 for i,b in enumerate(words[1:],1):
  if b in seen or a&b:continue
  seen.add(b)
  if link(words[1:i]+words[i+1:]):return True
 return False
@lru_cache(None)
def comp(a,b,da,db):
 if min(da+db,default=0)<0:return ()
 aa=tuple(combinations(range(len(a)),2)); bb=tuple(combinations(range(len(b)),2));
 ii=tuple(Id[(1<<a[i])|(1<<a[j])] for i,j in aa); jj=tuple(Id[(1<<b[i])|(1<<b[j])] for i,j in bb);
 return tuple(tuple((q,c) for q,c in zip(ii+jj,x+y) if c) for x in kcomp(da,aa) for y in kcomp(db,bb))

def patterns(a,b,da,db,wl):
 a=tuple(a);b=tuple(b);aa=[da]*len(a);bb=[db]*len(b)
 for w in wl:
  aa[a.index(w//4)]-=1;bb[b.index(4+w%4)]-=1
 yield from comp(a,b,tuple(aa),tuple(bb))

def build(num,eps,angles=False):
 name,edges=shapes[num];AG=[set()for _ in range(16)]
 for u,v in edges:AG[u].add(v);AG[v].add(u)
 need={(u,v):2-int(v in AG[u])-len(AG[u]&AG[v]) for u,v in combinations(range(16),2)}
 def wvalid(wl):
  if any(sum(v in AG[u] for v in wl)>1 for u in wl):return False
  return all(need[u,v]>0 for u,v in combinations(wl,2))
 @lru_cache(None)
 def wsets(q, choices):
  P=[a for a in range(16)if not(T[WW[a]]&q)]
  return tuple(wl for k in choices for wl in combinations(P,k)if wvalid(wl))
 hist=((10,16,4),(11,14,5)) if not eps else ((10,18,2),(10,18,2))
 ntype=(('NA2',2,0,1),('NAB',1,1,14),('NAAB',2,1,2)) if not eps else (('NA2',2,0,2),('NB2',0,2,2),('NAB',1,1,9),('NAAB',2,1,2),('NABB',1,2,2))
 if not eps:ntype=(ntype[0],ntype[1],('NABB',1,2,2)) # NABB is old core's two exceptional sites.
 oldN={n:(a,b)for n,a,b,_ in ntype}
 rows={};eq=lambda k,v:rows.__setitem__(k,v)
 AIR=dict(zip(F,FI))
 if angles:
  for f in F:eq(('cost',f),29);eq(('cap',f),5)
 wtotal=len(edges);assert wtotal in (8,12,16)
 eq(('anomaly',),(3*wtotal-16)//4)
 for a in range(16):eq(('WN',a),2);eq(('Wcount',a),1)
 if angles:
  for a in range(16):
   for s in (0,1):eq(('Wpositive',a,s),6)
 for u,v in combinations(range(16),2):eq(('Wpair',u,v),need[u,v])
 for s,xs in enumerate((VA,VB)):
  for i in xs:eq(('Vcount',i),5)
  for p,h in enumerate(hist[s]):eq(('hist',s,p),h)
 for n,_,_,k in ntype:eq(('Ncount',n),k)
 for k in ('PA','PB'):eq(('Pcount',k,0),3-eps);eq(('Pcount',k,1),eps)
 for a in range(16):
  for i in VA+VB:
   eq(('WVpairs',a,i),4*vol[WW[a]]*vol[i])
   eq(('WVedges',a,i),0)
 # retain individual V--V pair counts unless requested as shallow.
 for i,j in combinations(VA+VB,2):eq(('VVpairs',min(i,j),max(i,j)),4*vol[i]*vol[j])
 for i in VA+VB:eq(('VVsame',i),4*comb(vol[i],2))
 assert sum(v for k,v in rows.items()if k[0]=='WVpairs')==4*16*60
 assert sum(v for k,v in rows.items()if k[0] in ('VVpairs','VVsame'))==4*comb(60,2)
 for i in VA:
  for j in VB:eq(('VVedges',i,j),0)
 cols=[];indices={k:i for i,k in enumerate(rows)}
 def ingest(typ,q,p,da,db,choices):
  a=tuple(i for i in range(4)if not(q>>i&1) and da!=0)
  b=tuple(i for i in range(4,8)if not(q>>i&1) and db!=0)
  ident=Id[q] if q else None
  iz=type_to_side[typ]
  sets=[tuple(sorted(AG[Wc[ident]]))] if typ=='W' else wsets(q,choices)
  yn=0
  for wl in sets:
   if any(w//4 not in a or 4+w%4 not in b for w in wl):continue
   kval=len(wl)
   incongr=((kval-2)*(kval-4)//8 if iz in (0,1) else kval*(kval-2)//8)
   if incongr>(3*wtotal-16)//4:continue
   for d in patterns(a,b,da,db,wl):
    nz=d+tuple((WW[w],1)for w in wl)
    dd=dict(nz)
    if any(sum(dd.get(i,0) for i in I)>5 for I in FZ[q]):continue
    if iz in (0,1) and any(n>2 for j,n in d if S[j]!=iz):continue
    if iz in (0,1,2):
     # A local link is a matching. Old N labels are empty, and details of the old P/N edges
     # are ignored. Already present W--W links have to be matched first.
     unlinked=tuple(T[WW[w]] for w in wl if not AG[w].intersection(wl))
     words=tuple(sorted(unlinked+tuple(T[j] for j,r in d for _ in range(r))+(0,)*(p+2)+(240 if iz==0 else 15,)*p))
     if not link(words):continue
    L=Counter()
    if angles:
     for f,I in zip(F,FI):
      v=(f&q).bit_count() if q else 1
      j=sum(dd.get(i,0)for i in I)
      if v==1:L['cost',f]+=(j-1)*(j-2)//2
      elif v==2:
       L['cost',f]+=j*(j-1)//2
       if iz in (0,2) and j:
        # Count positive-shore edges from their VA endpoint, or once with
        # the ordered grid endpoint; both valid because the two sources of e are disjoint.
        e=j if iz==0 else sum(dd.get(i,0)for i in I if i>ident)
        L['cap',f]+=e;L['cost',f]+=5*e
      elif v==0:
       j=sum(dd.get(i,0)for i in AIR[255-f])
       L['cost',f]+=j*(j-1)//2
    if typ=='W':
     z=Wc[ident];L['Wcount',z]=1;L['anomaly',]+=incongr
     for j,t in d:L['WVedges',z,j]-=t;L['WVpairs',z,j]+=t
    else:
     for u,v in combinations(wl,2):L['Wpair',u,v]+=1
     if iz in (0,1):
      L['Vcount',ident]=1;L['hist',iz,p]=1;L['anomaly',]+=incongr
      for w in wl:
       L['WVedges',w,ident]+=1;L['WVpairs',w,ident]+=1
       if angles:L['Wpositive',w,1-iz]+=p
      for j,t in d:
       if iz!=S[j]:L['VVedges',min(ident,j),max(ident,j)]+=(1 if ident<j else -1)*t
       L['VVpairs',min(ident,j),max(ident,j)]+=t
     elif typ.startswith('N'):
      L['Ncount',typ]=1;L['anomaly',]+=incongr
      for w in wl:
       L['WN',w]+=1
       if angles:
        for j in (0,1):L['Wpositive',w,j]+=oldN[typ][j]
     else:L['Pcount',typ,p]=1
    for w,(j,t) in product(wl,d):L['WVpairs',w,j]+=2*t
    for j,t in d:L['VVsame',j]+=t*(t-1)
    for (j,t),(k,v) in combinations(d,2):L['VVpairs',min(j,k),max(j,k)]+=2*t*v
    cols.append(tuple(sorted((indices[key],val)for key,val in L.items() if val)));yn+=1
  return yn
 type_to_side={'VA':0,'VB':1,'W':2,'PA':3,'PB':3,**{n:4 for n,_,_,_ in ntype}}
 for s,xs in enumerate((VA,VB)):
  for i in xs:
   for p in range(3):ingest(('VA','VB')[s],T[i],p,4-p*(s==1),4-p*(s==0),(0,2,4,6,8))
 for i in WW:ingest('W',T[i],0,4,4,(0,))
 for n,a,b,_ in ntype:
  mx=2 if a*b==0 else (8 if eps else 6) if a+b==2 else (6 if eps else 4)
  ingest(n,0,0,4-a,4-b,tuple(range(0,mx+1,2)))
 for t in ('PA','PB'):
  for p in range(eps+1):ingest(t,0,p,0 if t=='PA' else 4-p,4-p if t=='PA' else 0,(0,))
 if angles:cols.extend(((indices['cap',f],1),) for f in F)
 return name,list(rows),list(rows.values()),sorted(set(cols))

def restrict(M,mode):
 name,rows,rhs,cols=M
 skip=[set(),{'VVpairs','VVsame','VVedges'},{'VVpairs','VVsame','VVedges','WVedges','WVpairs'},{'VVpairs','VVsame','VVedges','WVpairs'}][mode]
 use=[i for i,k in enumerate(rows)if k[0] not in skip]
 index={j:i for i,j in enumerate(use)}
 return name,[rows[i] for i in use],[rhs[i]for i in use],sorted({tuple((index[i],v)for i,v in c if i in index)for c in cols})

def trans(e): return sorted(tuple(sorted((4*(a%4)+a//4,4*(b%4)+b//4)))for a,b in e)

def ccanon(e):
 return min(tuple(sorted(tuple(sorted((4*pr[a//4]+pc[a%4],4*pr[b//4]+pc[b%4])))for a,b in e)) for pr,pc in product(permutations(range(4)),repeat=2))

shapes=json.loads(Path(__file__).with_name('w12-special-W-graphs.json').read_text())
from itertools import permutations as gperm
base=len(shapes)
allcy={ccanon(E)for _,E in shapes}
for i,(kind,E)in enumerate(tuple(shapes)):
 ee=trans(E)
 if ccanon(ee)not in allcy:
  allcy.add(ccanon(ee));shapes.append((kind+'-T',ee))
