from pathlib import Path
import sys,hashlib,base64,zlib,json,subprocess
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='47346e4a7751e912aef16e3e022324d8f1eb50458317d0dc8a95884eb4277de5'
exec(src.split(b'CERT=')[0])
CHARTS=json.loads(subprocess.check_output(['node',str(Path(__file__).with_name('charts.js')),sys.argv[2]]))
import itertools as It
from collections import Counter
def profile(t,m,swap=0):
 pos = list(range(2,6))
 aa = [i for i,v in enumerate(t) if v&3==1+swap]
 bb = [i for i,v in enumerate(t) if v&3==2-swap]
 cap = [i for i,v in enumerate(t) if v&3==3]
 ext = [i for i,v in enumerate(t) if v&3==0]
 if (len(cap),len(aa),len(bb),len(ext))!=(1,6,6,4):return
 c=cap[0];nn={frozenset(e)for e in m}
 edge=lambda u,v:frozenset((u,v))in nn
 if any(edge(i,j)for i,j in It.combinations(ext,2)):return
 def cgP(h):return 5 if t[c]>>h&1 else 6
 def cgM(h):return 5 if edge(h,c)else 6
 if sum(cgP(h)==5 for h in pos)!=sum(cgM(h)==5 for h in ext):return
 wing=[];hr=[]
 for gg,L in [(3,aa),(4,bb)]:
  for i in L:
   pp=tuple(sorted(cgP(h)for h in pos if t[i]>>h&1)); mm=tuple(sorted(cgM(h)for h in ext if edge(h,i)))
   assert len(pp)in(1,2)and len(mm)in(0,1)
   if pp.count(5)+mm.count(5)>1:return
   wing.append((gg,pp,mm))
 for h in pos:
  g=cgP(h);ms=tuple(sorted(cgM(s)for s in ext if t[s]>>h&1))
  if len(ms)not in(2,3):return
  cut=[15*(1 if g==5 else 2)-2*sum(t[i]>>h&1 and (t[i]>>2).bit_count()==2 for i in L)for L in (aa,bb)]
  if any(sum(t[i]>>h&1 for i in L)>2-(g==5)for L in (aa,bb)):return
  if len(ms)>3 or ms.count(5)>1:return
  hr.append((g,ms,*cut))
 return tuple(sorted(wing)),tuple(sorted(hr))
charts=sorted({v for _,t,m in CHARTS for f in [0,1]if (v:=profile(t,m,f))is not None})
print('total profiles',len(charts),flush=True)
from itertools import chain
sigW=sorted(set(chain.from_iterable(v[0] for v in charts)))
sigH=sorted(set(chain.from_iterable(v[1] for v in charts)))
print('ws',len(sigW),'hs',len(sigH),flush=True)
# new constraints use three tip labels per coarse region: ordinary, H on active positive shore, other H
def getforms(g):
 global gs
 gs=g;tips=[h for h in G for _ in range(dg[g,h])]
 if g<3:
  f=sorted(set(range(3))-{g});fixed=[tuple(sorted(f))]
  for v in f:tips.remove(v)
 elif g<6:fixed=[(g-3,g)];tips.remove(g-3);tips.remove(g)
 else:fixed=[]
 return sorted(set(tuple(sorted((*fixed,*r)))for r in prf(sorted(tips))))
def refinements(base,P,O):
 flat=sum((list(u)for u in base),[]);ans=set()
 def go(i,ix,tag,group,prior):
  if i==len(group):
   if tag==10:go(0,(),20,O,tuple(ix));return
   tmp=flat.copy()
   for jj in prior:tmp[jj]+=10
   for jj in ix:tmp[jj]+=20
   ans.add(tuple(sorted(tuple(sorted(tmp[j:j+2])) for j in range(0,14,2))))
   return
  for j,v in enumerate(flat):
   if v!=group[i] or j in prior or j in ix:continue
   if tag==10 and (j^1)in ix:continue
   if i and group[i]==group[i-1]and j<ix[-1]:continue
   go(i+1,ix+(j,),tag,group,prior)
 go(0,(),10,P,());return sorted(ans)
weights=[key(('chart',i))for i in range(len(charts))];E([(i,1)for i in weights],2)
CW=[Counter(q[0])for q in charts];CH=[Counter((g,m)for g,m,a,b in q[1])for q in charts]
AH=[Counter()for q in charts]
for i,q in enumerate(charts):
 for g0,m,tA,tB in q[1]:
  for g1,vv in [(3,tA),(4,tB)]:AH[i][g0,m,g1]+=vv
lawsW={sig:([(w,-n[sig])for w,n in zip(weights,CW)if n[sig]])for sig in sigW}
HS=sorted({(q[0],q[1])for q in sigH})
lawsH={sig:([(w,-n[sig])for w,n in zip(weights,CH)if n[sig]])for sig in HS}
tariff={(g0,k,g1):[(w,-n[g0,k,g1])for w,n in zip(weights,AH)if n[g0,k,g1]]for g0,k in HS for g1 in(3,4)}
refmass=defaultdict(list);refbl=defaultdict(list);ched=defaultdict(list);hhed=defaultdict(list)
for g in (3,4,5,6):
 ISW=(g<5);forms=getforms(g)
 opts=[(p0,o0)for gg,p0,o0 in sigW if gg==g] if ISW else [((),())]+[(m,())for gg,m in HS if gg==g]
 for t,base in enumerate(forms):
  for P,O in opts:
   for ms in refinements(base,P,O):
    z=key(('colmass',g,ms));refmass[g,t].append((z,1))
    if ISW:lawsW[g,P,O].append((z,sizes[g]))
    elif P:lawsH[g,P].append((z,sizes[g]))
    tip=tuple(v for xx in ms for v in xx)
    def cat(n):return Counter(tuple(sorted(tip[i]for i in ar))for ar in It.combinations(range(14),n)if len({i//2 for i in ar})==n)
    four=cat(4);three=cat(3);tb=defaultdict(list);de=defaultdict(list);allb=[]
    for co in sorted(four):
     same=sum(x1//10==1 for x1 in co);other=sum(x1//10==2 for x1 in co)
     if ISW and ((same+other and (g-3)in co)or same>1):continue
     if not ISW and P and same>1:continue
     ix=key(('colblock',g,ms,co));allb.append((ix,1))
     ck=(g,t,tuple(sorted(x%10 for x in co)));refbl[ck].append((ix,1))
     for v,n0 in Counter(co).items():de[v].append((ix,n0))
     for a,n0 in Counter(It.combinations(co,3)).items():tb[a].append((ix,n0))
    for a,ar in tb.items():U(ar+[(z,-three[a])])
    for lbl,mul in Counter(tip).items():
     U([(k,mul)for k,n in allb]+[(k,-n)for k,n in de[lbl]]+[(z,-50*mul)])
     U(de[lbl]+[(z,-20*mul)])
    if ISW:
     U(de[g-3]+[(z,-5)])
     for lbl,ni in Counter(tip).items():
      if lbl<10:continue
      rate=13 if lbl//10==1 and len(P)==2 else 15
      U(de[lbl]+[(z,-rate*ni)])
      ched[g,lbl%10].extend((k,n*sizes[g])for k,n in de[lbl])
    elif P:
     for g1 in(3,4):
      tariff[g,P,g1].extend((k,n*sizes[g])for k,n in de[g1])
      ched[g1,g].extend((k,-n*sizes[g])for k,n in de[g1])
     for lbl,ni in Counter(tip).items():
      if lbl<10:continue
      rate=15 if len(P)==2 else 13
      U(de[lbl]+[(z,-rate*ni)])
      if lbl%10!=g:hhed[0].extend((k,n*sizes[g]*(1 if g==5 else -1))for k,n in de[lbl])
for ar in lawsW.values():E(ar)
for ar in lawsH.values():E(ar)
for ar in tariff.values():U(ar)
for (g,t),ar in refmass.items():E(ar+[(idx['z',g,t],-1)])
for kk,vi in list(idx.items()):
 if kk[0]=='bl' and kk[1]in(3,4,5,6):refbl[kk[1],kk[2],tuple(sorted(a for a,b in kk[3]))].append((vi,-1))
for ar in refbl.values():E(ar)
for ar in ched.values():E(ar)
for ar in hhed.values():E(ar)
U([(x[0,C],1)],15)

w=json.loads(zlib.decompress(base64.b64decode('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')))
assert [len(l)for l in w]==[4610,330] and (len(keys),len(ub),len(eq))==(12564,24632,386)
alpha=Fr(53,64);coef=defaultdict(Fr);rhs=0
for jud,ar,bd,p in zip(w,[ub,eq],[uu,eb],[True,False]):
 for j,a,b in jud:
  wt=Fr(a,b);assert not p or wt>0
  if p and j==len(ub)-1:
   assert wt==alpha and ar[j]=={x[0,C]:1} and bd[j]==15;continue
  for vi,mult in ar[j].items():coef[vi]+=wt*mult
  rhs+=wt*bd[j]
mass={'d':433,'edge':500,'site':490,'chart':2,'z':7,'bl':490,'colmass':4,'colblock':280}
assert set(mass)=={k[0] for k in keys} and sum(k[0]=='edge'for k in keys)<=25
bounds=defaultdict(int)
for k,vi in idx.items():bounds[k[0]]=max(bounds[k[0]],int(vi==D)-alpha*int(vi==x[0,C])-coef[vi])
corrected=rhs+sum(mass[t]*v for t,v in bounds.items())
assert rhs+alpha*15==Fr(71453,192)
assert corrected+alpha*15<Fr(372152,1000)
assert corrected+alpha*16<373
print('PASS: D < 372.152 + (53/64)(r-15), all general reflected charts; D<=372 for every dark native positive edge.')
