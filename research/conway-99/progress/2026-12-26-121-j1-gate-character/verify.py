from itertools import combinations,product, permutations
from collections import Counter
from math import prod
def frame(eq):
 a=[1]*6;b=[1,1,-1,-1,-1,-1]
 u=[1,-1,1,1,-1,-1] if eq else [1,-1,1,-1,1,-1]
 v=[u[i]*(1 if i in ((0,1) if eq else (2,3)) else -1)for i in range(6)]
 return [[k*z for z in (a[i],b[i],u[i],v[i])]for i in range(6)for k in (1,-1)]
def bits(v):
 a,b,u,w=v
 return (int(a==b==-1),int(a==b==1),int(u==w==-1),int(u==w==1))
# wing0 carries A,B; wing1 A,C; wing2 B,C
ef=[(0,1,3,4),(0,2,3,5),(1,2,4,5)]
def ds0(eq,ash0=0):
 fr=frame(eq);z={}
 for aa,bb in combinations(range(12),2):
  if aa//2==bb//2:continue
  ka,kb=bits(fr[aa]),bits(fr[bb])
  if max(sum(ka),sum(kb))>1:continue
  kk=tuple(x+y for x,y in zip(ka,kb))
  if max(kk)>1:continue
  sig=tuple(x+y for x,y in zip(fr[aa],fr[bb]))
  z.setdefault((kk,sig),[]).append((aa,bb))
 return z
def gates():
 co=Counter();sol=[]
 for vv in product(ds0(True).items(),ds0(False).items(),ds0(False).items()):
  if [sum(v[0][0][i]for v in vv)for i in range(4)]!=[1,1,1,1]:continue
  charge=[0]*6
  for e,v in zip(ef,vv):
   for j,n in zip(e,v[0][1]):charge[j]+=n
  if any(charge):continue
  co[tuple(sum(v[0][0]) for v in vv)]+=prod(len(v[1]) for v in vv)
  sol.append(vv)
 assert len(sol)==16 and sum(co.values())==52;return sol
zsol=gates()
from collections import defaultdict as DD
def makeModel(vv,names,maxsec=15):
 # Names of 6 g-neighbor parent positions assigned from designated first/second canonical tips.
 poles=[0,2,4,6]; full=list(range(14));mate=lambda q:q^1
 lab=[(q,)for q in full]+[z for z in combinations(full,2)if z[1]!=mate(z[0])]
 li={p:i for i,p in enumerate(lab)};assert len(lab)==98
 GATES=[(0,2),(4,6)];rootsp=[tuple(sorted(n))for n in names];rootset=set(rootsp+GATES)
 fbits=[frame(True),frame(False),frame(False)]
 def mm(r,h):return ef[r].index(h)if h in ef[r] else -1
 vals=[];nx=0;cons=[];coeff=[];lower=[];upper=[]
 def add(di,lo,hi):
  nonlocal cons
  cons.append(di);lower.append(lo);upper.append(hi)
 def ex(z):add({v:1 for v in z},1,1)
 ass=DD(list);uniq=DD(list);occ=DD(list);sig=DD(lambda:DD(int));pol=DD(list); rv={}
 # Variable indexes X(r,label,tip); all graph incidence, field values in half-units.
 allx=[]
 for r,kv in enumerate(vv):
  targets=dict(zip(kv,names[r]))
  for i,fs in enumerate(fbits[r]):
   bs=bits(fs)
   for lid,q in enumerate(lab):
    if i in targets:
     if q!=(targets[i],):continue
    elif len(q)!=2 or q in rootset:continue
    else:
     if tuple(int(t in q)for t in poles)!=bs:continue
     if any((t in q)!=(k//2==i//2) for k,t in targets.items()):continue
    v=nx;nx+=1;ass[r,i].append(v);uniq[q].append(v);occ[r,q].append(v);allx.append((r,i,q,v))
    for h,fv in zip(ef[r],fs):sig[h,q][v]=fv
    if len(q)==2:
     for s0 in range(4):
      if poles[s0]in q:pol[s0,q].append(v)
    rv[r,i,q]=v
 for r in range(3):
  for i in range(12):ex(ass[r,i])
 for q,ids in uniq.items():add({v:1 for v in ids},0,1)
 # Each root is exactly at the label formed by its two g parent tips.
 for r,rootp in enumerate(rootsp):
  for q in range(14):
   want=2-(q in rootp)-(mate(q)in rootp)-sum(q in rootsp[n]for n in range(3)if n!=r)
   z=[v for rr,i,e,v in allx if rr==r and len(e)==2 and q in e]
   add({v:1 for v in z},want,want)
 # Each one-pole graph vertex is a polar tip or a private dark colored by unique ray.
 dark=DD(list);dk={}
 for si,w in enumerate(poles):
  offset=3*(si//2)
  for q0 in range(14):
   if q0 in poles or q0==mate(w):continue
   q=tuple(sorted((w,q0)))
   ds=[]
   for h in range(offset,offset+3):
    v=nx;nx+=1;ds.append(v);dk[si,q0,h]=v;dark[si,h].append(v)
    sig[h,q][v]=(-2 if si%2==0 else 2)
   ex(ds+pol[si,q])
  for h in range(offset,offset+3):add({v:1 for v in dark[si,h]},2,2)
 # g's neighbors not in its wings or polar endpoint have zero field value.
 ownvals=[[0]*14 for h in range(6)]
 for r,kv in enumerate(vv):
  for kk,q in zip(kv,names[r]):
   for h,fv in zip(ef[r],fbits[r][kk]):ownvals[h][q]=fv
 for si,w in enumerate(poles):
  for h in range(3*(si//2),3*(si//2)+3):ownvals[h][w]=(2 if si%2==0 else -2)
 # All individual row equations at the 14 full known root stations.
 for h in range(6):
  for q0 in range(14):
   d={v:z for q in lab if len(q)==2 and q0 in q for v,z in sig[h,q].items()}
   rhs=-4*int(ownvals[h][q0])-int(ownvals[h][mate(q0)])
   add(d,rhs,rhs)
 # For all six named g-neighbor wing tips, prescribing exactly which private
 # same-closure dark an active tip sees by its sign (unless the dark is a pole).
 for r,kv in enumerate(vv):
  for kk,q in zip(kv,names[r]):
   mask=bits(fbits[r][kk])
   for h,z in zip(ef[r],fbits[r][kk]):
    sidx=2*(h//3)+(z==1) # z=+1 means adjacent negative: pole y if coincident; private negative lives in x shore!
    # if z=+1 adjacent negative dark: either y, or private negative in N(x).
    darkpole=2*(h//3)+(z==1)
    if mask[darkpole]:continue
    if sum(mask[2*(h//3):2*(h//3)+2]):raise AssertionError()
    privsi=2*(h//3)+(z==-1)
    if (privsi,q,h) in dk:add({dk[privsi,q,h]:1},1,1)
    else:return None,('no-required-dark',r,kk,h,q)
 return cons,lower,upper,nx
def namedSol():
 for v in zsol:
  for ww in product(*(vv[1]for vv in v)):
   nm=[];nonp=iter([8,10]);ok=1
   for r,p in enumerate(ww):
    f=frame(r==0);n=[]
    for t in p:
     ms=bits(f[t])
     if any(ms):n.append([1,3,5,7][ms.index(1)])
     else:n.append(next(nonp))
    nm.append(tuple(n))
   yield ww,nm

cert={"0":[[[226,1,1],[240,1,1],[254,-1,1]],2],"1":[[[5,1,2],[6,1,2],[23,1,2],[34,1,2],[212,1,1],[232,1,1],[244,1,1],[256,1,1],[272,1,1],[282,1,1],[216,-1,1],[228,-1,1],[246,-1,1],[260,-1,1],[268,-1,1],[284,-1,1]],8],"2":[[[4,1,2],[7,1,2],[23,1,2],[34,1,2],[212,1,1],[232,1,1],[244,1,1],[256,1,1],[272,1,1],[282,1,1],[216,-1,1],[228,-1,1],[246,-1,1],[260,-1,1],[268,-1,1],[284,-1,1]],8],"3":[[[34,1,2],[244,1,1],[258,1,1],[272,1,1],[214,-1,1],[228,-1,1],[284,-1,1]],2],"4":[[[23,1,2],[122,1,1],[212,1,1],[282,1,1],[246,-1,1],[260,-1,1],[274,-1,1]],2],"5":[[[5,1,2],[6,1,2],[22,1,2],[35,1,2],[218,1,1],[226,1,1],[244,1,1],[258,1,1],[270,1,1],[282,1,1],[214,-1,1],[230,-1,1],[246,-1,1],[254,-1,1],[274,-1,1],[284,-1,1]],8],"6":[[[4,1,2],[7,1,2],[22,1,2],[35,1,2],[218,1,1],[226,1,1],[244,1,1],[258,1,1],[270,1,1],[282,1,1],[214,-1,1],[230,-1,1],[246,-1,1],[254,-1,1],[274,-1,1],[284,-1,1]],8],"7":[[[35,1,2],[212,1,1],[226,1,1],[282,1,1],[246,-1,1],[260,-1,1],[274,-1,1]],2],"8":[[[22,1,2],[244,1,1],[258,1,1],[272,1,1],[214,-1,1],[228,-1,1],[284,-1,1]],2],"9":[[[32,1,2],[124,1,1],[128,1,1],[246,1,1],[284,1,1],[228,-1,1],[274,-1,1]],2],"10":[[[32,1,2],[246,1,1],[284,1,1],[214,-1,1],[228,-1,1],[260,-1,1],[274,-1,1]],2],"11":[[[9,1,2],[10,1,2],[21,1,2],[32,1,2],[212,1,1],[230,1,1],[246,1,1],[258,1,1],[268,1,1],[284,1,1],[218,-1,1],[228,-1,1],[244,-1,1],[256,-1,1],[274,-1,1],[282,-1,1]],8],"12":[[[8,1,2],[11,1,2],[21,1,2],[32,1,2],[212,1,1],[230,1,1],[246,1,1],[258,1,1],[268,1,1],[284,1,1],[218,-1,1],[228,-1,1],[244,-1,1],[256,-1,1],[274,-1,1],[282,-1,1]],8],"13":[[[20,1,2],[124,1,1],[246,1,1],[284,1,1],[214,-1,1],[260,-1,1],[274,-1,1]],2],"14":[[[20,1,2],[124,1,1],[246,1,1],[284,1,1],[214,-1,1],[260,-1,1],[274,-1,1]],2],"15":[[[9,1,2],[10,1,2],[20,1,2],[33,1,2],[216,1,1],[226,1,1],[246,1,1],[254,1,1],[272,1,1],[284,1,1],[214,-1,1],[232,-1,1],[244,-1,1],[260,-1,1],[270,-1,1],[282,-1,1]],8],"16":[[[8,1,2],[11,1,2],[20,1,2],[33,1,2],[216,1,1],[226,1,1],[246,1,1],[254,1,1],[272,1,1],[284,1,1],[214,-1,1],[232,-1,1],[244,-1,1],[260,-1,1],[270,-1,1],[282,-1,1]],8],"33":[[[152,1,1],[256,1,1],[228,-1,1]],2],"50":[[[150,1,1],[226,1,1],[254,1,1]],2],"51":[[[154,1,1],[216,1,1],[272,1,1]],2]}
ss=list(namedSol());seen=set();count=0
for j,(wv,nm) in enumerate(ss):
 assert set(nm[0])=={8,10}
 assert all(len(set(w)&{1,3})==len(set(w)&{5,7})==1 for w in nm[1:])
 u,v=[frame(True)[i] for i in wv[0]]
 if u[0]*u[2]!=v[0]*v[2]:continue
 seen.add(str(j));rows,lo,hi,n=makeModel(wv,nm);rc,margin=cert[str(j)];cc=[0]*n;bb=0
 for i,sg,weight in rc:
  assert sg in (-1,1) and weight>0 and 0<=i<len(rows)
  bb+=weight*sg*(hi[i] if sg>0 else lo[i])
  for k,h in rows[i].items():cc[k]+=sg*weight*h
 assert sum(min(0,z) for z in cc)-bb==margin>0
 count+=1
assert len(ss)==52 and count==20 and seen==set(cert)
print('PASS 52 gate templates; 20 same-character branches infeasible by exact finite box certificates; 32 opposite-character templates remain')
