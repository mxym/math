from pathlib import Path
import sys,hashlib,base64,zlib,json
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='47346e4a7751e912aef16e3e022324d8f1eb50458317d0dc8a95884eb4277de5'
assert src.count(b'CERT=')==1
exec(src.split(b'CERT=')[0])
# refined dark-edge profiles, with cross-form consistency
def coarse(x):return 6 if x==7 else x
def coarseform(ms):return tuple(sorted(tuple(sorted(coarse(k)for k in pair)) for pair in ms))
def coarsepair(t): return tuple(coarse(v)for v in t)
def getforms(g):
 global gs
 gs=g;tips=[h for h in G for _ in range(dg[g,h])]
 if g<3:
  f=sorted(set(range(3))-{g});fixed=[tuple(sorted(f))]
  for v in f:tips.remove(v)
 elif g<6:fixed=[(g-3,g)];tips.remove(g-3);tips.remove(g)
 else:fixed=[]
 return sorted(set(tuple(sorted((*fixed,*r)))for r in prf(sorted(tips))))
refmass=defaultdict(list);refbl=defaultdict(list);ched=defaultdict(list);hstat=[]
for g in [3,4,6]:
 forms=getforms(g)
 byrole=defaultdict(list)
 for t,of in enumerate(forms):
  flat=sum((list(p)for p in of),[]);sites=[j for j,x0 in enumerate(flat)if x0==6]
  options=(1,2) if g<6 else (0,2)
  for k in options:
   ss=set()
   for Hix in It.combinations(sites,k):
    if g<6 and (any(flat[i^1]==7-g for i in Hix)or any((i^1)in Hix for i in Hix)):continue
    if g==6 and k:
     ind=[i for i,x1 in enumerate(flat)if x1 in(3,4)or i in Hix]
     if any((i^1) in ind for i in ind):continue
    ll=flat.copy()
    for i in Hix:ll[i]=7
    ss.add(tuple(sorted(tuple(sorted(ll[i:i+2]))for i in range(0,14,2))))
   for ms in sorted(ss):
    z=key(('Ymass',g,ms));byrole[k].append((z,1))
    refmass[g,t].append((z,1));lab=[s for pair in ms for s in (pair,pair[::-1])]
    cat=lambda n:Counter(tuple(sorted(lab[i]for i in ar))for ar in It.combinations(range(14),n)if len({i//2 for i in ar})==n)
    a4,a3=cat(4),cat(3);tb=defaultdict(list);de=defaultdict(list);allb=[]
    for co in sorted(a4):
     typ=[a for a,b in co]
     if g<6 and (typ.count(7)+typ.count(g-3)>1):continue
     if g==6 and k and typ.count(7)>1:continue
     ck=(g,t,tuple(sorted(coarsepair(s) for s in co)));bk0=('bl',*ck)
     assert bk0 in idx
     ix=key(('Yblock',g,ms,co));refbl[ck].append((ix,1));allb.append((ix,1))
     for s,n0 in Counter(typ).items():de[s].append((ix,n0))
     for a,n0 in Counter(It.combinations(co,3)).items():tb[a].append((ix,n0))
    for a,ar in tb.items():U(ar+[(z,-a3[a])])
    for x0,v in Counter(a for a,b in lab).items():
     U([(j,v)for j,_ in allb]+[(j,-n)for j,n in de[x0]]+[(z,-50*v)])
     U(de[x0]+[(z,-20*v)])
    if g<6:
     E(de[g-3]+[(z,-4)])
     U(de[7]+[(z,-(15 if k==1 else 13*k))])
     ched[g].extend([(j,n*sizes[g])for j,n in de[7]])
    if g==6 and k:
     for g1 in(3,4):
      U(de[g1]+[(z,-28)])
      ched[g1].extend([(j,-n*60)for j,n in de[g1]])
     U(de[7]+[(z,-30)])
     hstat+=allb
 for k,ar in byrole.items():
  E(ar,Fr(1 if k==2 else 2,3)if g<6 else Fr(8 if k else 52,60))
for (g,t),ar in refmass.items():E(ar+[(idx['z',g,t],-1)])
for ck,ar in refbl.items():E(ar+[(idx[('bl',*ck)],-1)])
# Missing refined columns force old variable zero.
for kk,vi in list(idx.items()):
 if kk[0]=='bl' and kk[1] in (3,4,6)and kk[1:]not in refbl:E([(vi,1)])
for a in (3,4):E(ched[a])
E([(x[0,C],1)],16)

w=json.loads(zlib.decompress(base64.b64decode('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')))
coef=defaultdict(Fr);rhs=Fr()
assert [len(v) for v in w]==[809,279]
for tt,ar,bd,positive in zip(w,[ub,eq],[uu,eb],[True,False]):
 for j,a,b in tt:
  wt=Fr(a,b);assert not positive or wt>0
  for vi,mult in ar[j].items():coef[vi]+=wt*mult
  rhs+=wt*bd[j]
assert (len(keys),len(ub),len(eq))==(4143,14152,1033)
assert all(coef[i]>=(i==D)for i in range(len(keys)))
assert rhs==Fr(17903,48)<373
assert max((23096+53*i)//64 for i in range(16))==373
print('PASS: 4,143 columns; 809 nonnegative + 279 signed exact prices prove r=16 => 48D<=17903. Globally D<=373 for this dark-edge stratum.')
