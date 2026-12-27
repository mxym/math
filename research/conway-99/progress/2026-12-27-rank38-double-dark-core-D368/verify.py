from pathlib import Path
import sys,hashlib,base64,zlib,json,subprocess
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='47346e4a7751e912aef16e3e022324d8f1eb50458317d0dc8a95884eb4277de5'
exec(src.split(b'CERT=')[0])
folder=Path(__file__).resolve().parent
CHARTS=json.loads(subprocess.check_output(['node',str(folder/'charts.js'),sys.argv[2]]))
JSCORE=(folder/'core.js').read_text()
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
U([(x[0,C],1)],16)
import json,base64,zlib,subprocess
jdat=json.loads(zlib.decompress(base64.b64decode(subprocess.run(['node','-'],input=JSCORE,text=True,check=True,stdout=subprocess.PIPE).stdout)))
bank=defaultdict(list);ckeys=jdat['keys'];ccols=[]
for vi,kk in enumerate(keys):
 if kk[0]!='colblock':continue
 _,g,ms,co=kk;aa=[s%10 for s in co];HH=sum(v>=10 for v in co)
 if g<5:
  fe='w,'+','.join(map(str,[aa.count(g-3),aa.count(g),aa.count(7-g),sum(v//10==1 for v in co),sum(v//10==2 for v in co)]))
 else:
  a,b=sorted((aa.count(3),aa.count(4)));nc=aa.count(2);ish=any(v>=10 for pair in ms for v in pair)
  fe=('h,'+','.join(map(str,[a,b,nc,HH])))if ish else('f,'+','.join(map(str,[a,b,nc])))
 bank[fe].append((vi,sizes[g]))
bank['cap'].append((x[2,C],1));bank['lock'].append((x[0,C],1))
for ii,ar in enumerate(jdat['co']):
 vi=key(('core',ii));ccols.append(vi)
 for k,mult in Counter(ar).items():
  if not ckeys[k].startswith("s,"):bank[ckeys[k]].append((vi,-mult))
for fe,arr in bank.items():E(arr)
E([(vi,1)for vi in ccols]+[(D,-1)])
from functools import lru_cache
from collections import defaultdict,Counter
import itertools as It
Z7=tuple(range(7));FL=(0,1,3,2,5,4,6)
VS=(2,1,12,12,4,4,64)
def pal_chart(t,m,sw):
 old=profile(t,m,sw)
 if old is None:return
 N=[set()for _ in range(23)]
 def edge(i,j):N[i].add(j);N[j].add(i)
 edge(0,1)
 for i,v in enumerate(t):
  for j in range(6):
   if v>>j&1:edge(6+i,j)
 for a,b in m:edge(6+a,6+b)
 cc=next(i for i in range(6,23)if 0 in N[i] and 1 in N[i])
 H=list(range(2,6));GH=[i for i in range(6,23)if i!=cc and not({0,1}&N[i])]
 lab=[0,0,4,4,4,4]+[1 if i==cc else 5 if i in GH else 2 for i in range(6,23)]
 ss=[]
 for i in range(23):
  if lab[i]not in (0,1,2,4):continue
  g=lab[i];nc=Counter(lab[q]for q in N[i])
  mate=Counter(tuple(sorted((lab[j],lab[k])))for j,k in It.combinations(N[i],2)if k in N[j])
  if g==0:
   nc[3]=6
   # Both colors balanced six each in private wing and same-color mate count identical.
   mate[3,3]=mate[2,2];mate[2,3]=6-2*mate[2,2]
  if g==2:nc[3]=2-nc[2]
  if g==4:nc[3]=4-2*int(cc in N[i])-nc[2]
  nc[6]=14-sum(nc.values())
  assert nc[6]>=0
  # root's wing mate is paired with TT; if not in Y, it is a color-3 wing.
  if g==2 and not mate[0,2]:mate[0,3]=1
  ds=tuple(nc[i]for i in Z7)
  forced=tuple(sorted(p for p,n in mate.items()for _ in range(n)))
  ss.append((g,ds,forced))
 return old,tuple(sorted(ss))
CP=sorted({xx for _,t,m in CHARTS for sw in(0,1) if (xx:=pal_chart(t,m,sw))is not None})
SW=sorted({s for v in CP for s in v[1]})
print('chart variants',len(CP),'local ports',len(SW),flush=True)
def ey(g):return (1,-1,-1,0,1,-1,0)[g]
def permitted(g,u,v):
 T=[g,u,v]
 for a,b in It.combinations(T,2):
  if 0 in (a,b)and max(a,b)in (4,5,6):return False
  if 1 in(a,b)and (a==b or max(a,b)in (2,3)):return False
  if a==b and a in(4,5):return False
 if T.count(0)>=2 and sorted(T)!=[0,0,1]:return False
 for L in (T,[FL[i]for i in T]):
  if [ey(i)for i in L]==[-1]*3:return False
 return True
@lru_cache(None)
def allmatch(g,L):
 if not L:return ((),)
 u=L[0];ar=[]
 for v in sorted(set(L[1:])):
  if not permitted(g,u,v):continue
  K=list(L[1:]);K.remove(v)
  for r in allmatch(g,tuple(K)):ar.append(tuple(sorted(((u,v),)+r)))
 return tuple(sorted(set(ar)))
def gettypes(g,ds,force):
 mp=[i for i,a in enumerate(ds)for _ in range(a)]
 for u,v in force:
  mp.remove(u);mp.remove(v)
 if g==0:
  assert not mp;return [force]
 result=[]
 for tail in allmatch(g,tuple(mp)):
  # If both tips are named in this genuine Y chart, their adjacency is known regardless other completions.
  if g!=6 and any(a not in(3,6)and b not in(3,6)for a,b in tail):continue
  if g==1 and any(0 in p for p in tail):continue
  result.append(tuple(sorted(force+tail)))
 return result
states={}
for s in SW:
 for ms in gettypes(*s):states[s,ms]=1
ZDATA=[]
for c in(0,1):
 for a in range(3):
  for b in range(3):
   d=2-c+a-b;e=2-c-a+b
   if min(d,e)<0:continue
   ds=(0,c,d,e,a,b,14-(c+d+e+a+b));s=(6,ds,());ZDATA.append(s)
   for ms in gettypes(*s):states[s,ms]=1
print('palette star types',len(states),Counter(s[0]for s,m in states),flush=True)
cw2=[key(('palchart',k))for k in range(len(CP))]
for j,st in enumerate(charts):E([(cw2[i],1)for i,(s,L) in enumerate(CP) if s==st]+[(weights[j],-1)])
pbank=defaultdict(list); masses=defaultdict(list); moment=defaultdict(list);edges=defaultdict(list);tri=defaultdict(lambda:defaultdict(list))
for j,(old,alls) in enumerate(CP):
 for s,n in Counter(alls).items():masses[s].append((cw2[j],-Fr(n,2 if s[0]in(0,1)else 1)))
def sfeature(g,ar):
 basic=lambda g,ar:str(g)+','+''.join(map(str,sorted(ar)))
 return 's,'+min(basic(g,ar), basic(FL[g],[FL[v]for v in ar]))
known={x for x in ckeys if x.startswith('s,')};z64=[]
for j,((s,ms),_)in enumerate(states.items()):
 g,ds,force=s
 z=key(('pamass',j));masses[s].append((z,1))
 if g==6:z64.append((z,1))
 for f in (Z7,FL):
  gg=f[g];dd=[ds[f[v]]for v in Z7];mt=Counter(tuple(sorted((f[a],f[b])))for a,b in ms)
  for a in Z7:
   for b in range(a,7):
    n=(dd[a]*(dd[a]-1)//2 if a==b else dd[a]*dd[b]);e=(Fr(dd[a],2) if a==b and gg==a else dd[b] if a!=b and gg==a else 0)
    if n+e:moment[a,b].append((z,n+e))
    if a<b and gg in(a,b):
     dd0=dd[b] if gg==a else -dd[a]
     if dd0:edges[a,b].append((z,dd0))
  for (a,b),n in mt.items():
   tt=tuple(sorted((a,b,gg)));tri[tt][gg].append((z,Fr(n,tt.count(gg))))
 flat=[v for p in ms for v in p]
 def cat(n):return Counter(tuple(sorted(flat[i]for i in ar))for ar in It.combinations(range(14),n)if len({i//2 for i in ar})==n)
 cc4,cc3,cc2=cat(4),cat(3),cat(2);ts=defaultdict(list);ps=defaultdict(list);es=defaultdict(list);allb=[]
 for co,n in sorted(cc4.items()):
  fe=sfeature(g,co)
  if fe not in known:continue
  v=key(('pablock',j,co));allb.append((v,1));pbank[fe].append((v,1))
  for a,m in Counter(It.combinations(co,3)).items():ts[a].append((v,m))
  for a,m in Counter(It.combinations(co,2)).items():ps[a].append((v,m))
  for a,m in Counter(co).items():es[a].append((v,m))
 for t,ar in ts.items():U(ar+[(z,-cc3[t])])
 for t,ar in ps.items():U(ar+[(z,-5*cc2[t])])
 for a,ar in es.items():
  U(ar+[(z,-20*ds[a])])
  U([(v,ds[a])for v,_ in allb]+[(v,-m)for v,m in ar]+[(z,-50*ds[a])])
E(z64,64)
for s,ar in masses.items():
 if s[0]!=6:E(ar)
for ar in edges.values():E(ar)
for (a,b),ar in moment.items():
 fak=VS[a]*(VS[a]-1)//2 if a==b else VS[a]*VS[b]
 E(ar,4*fak)
for tt,gg in tri.items():
 anchor=next(iter(sorted(set(tt))));old=gg[anchor]
 for q in sorted(set(tt)-{anchor}):E(old+[(v,-n)for v,n in gg[q]])
for vi,ar in zip(ccols,jdat['co']):
 for k,m in Counter(ar).items():
  if ckeys[k]in known:pbank[ckeys[k]].append((vi,-m))
for ar in pbank.values():E(ar)
# Fractional separation; replay uses only the individually named pure-integer rows.
from functools import lru_cache
@lru_cache(None)
def matching(adj):
 if not any(adj):return 0
 i=next(i for i in range(len(adj))if adj[i])
 ca=adj[i];aa=list(adj);aa[i]=0
 for j in range(len(adj)):aa[j]&=~(1<<i)
 val=matching(tuple(aa))
 for j in range(len(adj)):
  if ca>>j&1:
   b=aa.copy();b[j]=0
   for k in range(len(adj)):b[k]&=~(1<<j)
   val=max(val,1+matching(tuple(b)))
 if matching.cache_info().currsize>450000:matching.cache_clear()
 return val
pindex=lambda a,b:max(a,b)*(max(a,b)+1)//2+min(a,b)
Pvars=defaultdict(dict)
for vi,k in enumerate(keys):
 if k[0]=='pablock':Pvars[k[1]][k[2]]=vi
ports=list(states)
@lru_cache(None)
def shapeCut(j,u,v):
 s,ms=ports[j];flat=[a for p in ms for a in p]
 opts=defaultdict(dict);scs=Pvars[j]
 for co,vi in scs.items():
  rr=Counter()
  for p,q in It.combinations(range(4),2):
   if tuple(sorted((co[p],co[q])))!=(u,v):continue
   a,b=[co[t]for t in range(4)if t not in(p,q)]
   rr[pindex(a,b)]+=1
  for ab,n in rr.items():opts[ab][vi]=n
 costs=Counter()
 for i,k in It.combinations(range(14),2):
  if i//2==k//2 or tuple(sorted((flat[i],flat[k])))!=(u,v):continue
  rest=tuple(sorted(ms[q]for q in range(7)if q not in (i//2,k//2)))
  costs[rest]+=1
 return opts,costs
@lru_cache(None)
def mats(j,u,v,rest,mask):
 rr=sum((list(x)for x in rest),[]);aa=[0]*10
 for i,k in It.combinations(range(10),2):
  if i//2!=k//2 and (mask>>pindex(rr[i],rr[k]))&1 and tuple(sorted((u,v,rr[i],rr[k])))in Pvars[j]:aa[i]|=1<<k;aa[k]|=1<<i
 return matching(tuple(aa))
def makecut(j,u,v,mask):
 opts,costs=shapeCut(j,u,v); row=defaultdict(int)
 for ab,dd in opts.items():
  if mask>>ab&1:
   for vi,n in dd.items():row[vi]+=n
 cap=sum(n*mats(j,u,v,rest,mask)for rest,n in costs.items())
 row[idx['pamass',j]]-=cap
 return row

assert len(jdat['co'])==6663 and jdat['ct']==63579 and len(CP)==174 and len(states)==372
fixed=json.loads(zlib.decompress(base64.b64decode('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')))
for k in fixed:U(list(makecut(*k).items()),0)
assert len(fixed)==486 and (len(keys),len(ub),len(eq))==(26215,39069,695)
w=json.loads(zlib.decompress(base64.b64decode((folder/'prices.b64').read_bytes())))
assert [len(v)for v in w]==[6740,218]
mass={'d':433,'edge':500,'site':490,'chart':2,'z':7,'bl':490,'colmass':4,'colblock':280,'core':433,'palchart':2,'pamass':99,'pablock':6930}
assert set(mass)=={k[0]for k in keys} and sum(k[0]=='edge'for k in keys)<=25
cc=defaultdict(Fr);rhs=Fr()
for jud,ar,bd,sg in zip(w,[ub,eq],[uu,eb],[True,False]):
 for j,a,b in jud:
  wt=Fr(a,b);assert not sg or wt>0
  for vi,mult in ar[j].items():cc[vi]+=wt*mult
  rhs+=wt*bd[j]
bounds=defaultdict(int)
for k,vi in idx.items():bounds[k[0]]=max(bounds[k[0]],int(vi==D)-cc[vi])
cost=rhs+sum(mass[t]*v for t,v in bounds.items())
assert cost<Fr(368707,1000)<369
print('PASS: 805 boundary positions, 63,579 double fields, 6,663 core types, 372 physical star types, 486 exact matching rows; corrected rational bound D<368.707. D=369..372 all excluded.')
