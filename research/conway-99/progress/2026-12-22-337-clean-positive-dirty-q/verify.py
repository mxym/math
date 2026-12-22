#!/usr/bin/env python3
"""Integer verification of Conway-99, fixed three stars, unique negative cap at the free positive root."""
from itertools import product, combinations, combinations_with_replacement
from pathlib import Path
from collections import Counter
import ast, json, sys

I3=((0,1,2),(1,2,0),(2,0,1)); pairs=((0,1),(0,2),(1,2))
def getF(m,n):
 if n<0 or n>4*m:return 10**9
 if not m:return 0
 q,r=divmod(n,m)
 return m*q*(q-1)//2+r*q
def coarse(ep,eq):
 kD,kW=9+ep+eq,2+eq
 k=kD+kW;assert k<=13
 for x,y,z in combinations_with_replacement(range(k-11,k-9),3):
  S=((0,x,y),(x,0,z),(y,z,0))
  for g,h,lz in product(range(x+1),range(y+1),range(z+1)):
   LC=((0,g,h),(g,0,lz),(h,lz,0))
   for tD in range(1+min(x-g,y-h,z-lz)):
    for tW in range(1+min(g,h,lz)):
     AA=[kD-(S[i][j]-LC[i][j])-(S[i][l]-LC[i][l])+tD for i,j,l in I3]
     WW=[kW-LC[i][j]-LC[i][l]+tW for i,j,l in I3]
     if min(AA+WW)<0 or sum(WW)+g+h+lz-2*tW>10: continue
     gg=[]
     for i,j,l in I3:
      a=AA[i]
      rj,rl=k-S[i][j],k-S[i][l]
      ov=S[j][l]-LC[j][l]-tD+WW[i]
      assert 0<=ov<=min(rj,rl)
      m=min(getF(ov,n)+getF(rj-ov,4*a-n)+getF(rl-ov,4*a-n) for n in range(4*ov+1))
      gg.append(m+max(0,4*a-24)-a*(a-1))
     if max(gg)<=0:yield (x,y,z,g,h,lz,tD,tW)
def model(ep,eq,caps,data):
 x,y,z,f,g,h,tD,tW=data
 S=((0,x,y),(x,0,z),(y,z,0))
 L=((0,f,g),(f,0,h),(g,h,0))
 kD,kW=9+ep+eq,2+eq
 k=kD+kW
 rad=[k-v for v in (x,y,z)]
 # Varying classes D single, D double, W single zero, W double zero (groups of 3).
 A=[kD-S[i][j]+L[i][j]-S[i][l]+L[i][l]+tD for i,j,l in I3]
 X=[S[j][l]-L[j][l]-tD for i,j,l in I3]
 V=[kW-L[i][j]-L[i][l]+tW for i,j,l in I3]
 U=[L[j][l]-tW for i,j,l in I3]
 sizes=A+X+V+U
 K=[]
 for gg,bb in enumerate((A,X,V,U)):
  for i,n in enumerate(bb):
   b=tuple(-int((j==i)==(gg in (0,3)))for j in range(3))
   K.append((f'core{gg}{i}',n,b,0 if gg<2 else 2))
 # coordinates corners p,q,v,w.
 for c in range(4):K.append(('corner'+str(c),1,(1 if c<2 else -1,)*3,12 if c<2 else 3))
 for ll,(i,j)in enumerate(product(range(2),range(2,4))):
  K.append((f'cap{i}{j}',1,(-caps[ll],)*3,(1<<i)|(1<<j)))
 nh=[8-ep,10-sum(V+U)-tW,4-caps[0]-caps[2],4-caps[1]-caps[3]]
 nz=[10-nh[0],tW,10-nh[2],10-nh[3]]
 for i in range(4):
  K.append(('wingneg'+str(i),nh[i],(-1,)*3,1<<i))
  K.append(('wingzero'+str(i),nz[i],(0,)*3,1<<i))
 K += [('darkfixedneg',tD,(-1,)*3,0),('darkfixedzero',51-tD-sum(A+X),(0,)*3,0)]
 assert sum(c[1] for c in K)==99 and all(c[1]>=0 for c in K)
 cpad=12
 signs=[tuple(b[i]-b[j] for i,j in pairs) for _,_,b,_ in K]
 profiles=[]
 for c,(nm,n,b,mask) in enumerate(K):
  if n==0:continue
  sp=(mask&3).bit_count()
  sn=(mask>>2).bit_count()
  if cpad<=c<cpad+4:
   pp=[tuple(sizes[i] if i>=6 and nm=='corner1' else 0 for i in range(cpad))]
  else:
   mm=[min(4,sizes[i]-int(c==i)) if not any(u*v==1 for u,v in zip(signs[c],signs[i])) else 0
       for i in range(cpad)]
   if mask==2:
    for i in range(6,cpad):
     if any(b[j]==0 and K[i][2][j]==0 for j in range(3)):mm[i]=0
   bound=(1 if mask&2 else 2)-sn
   assert bound>=0
   allow=[]
   mW=[]
   for wrow in product(*[range(m+1)for m in mm[6:]]):
    if sum(wrow)>bound:continue
    wsum=[sum(wrow[t-6]for t in range(6,cpad) if K[t][2][i]==-1)-4*b[i] for i in range(3)]
    for ll in range(max(wsum[i]-mm[3+i]for i in range(3)),1+min(wsum[i]+mm[i]for i in range(3))):
     rr=[]
     for i in range(3):
      k0=ll-wsum[i]
      rr.append([(v+k0,v)for v in range(max(0,-k0),1+min(mm[3+i],mm[i]-k0))])
     for t0,t1,t2 in product(*rr):
      d=(t0[0],t1[0],t2[0],t0[1],t1[1],t2[1],*wrow)
      if sum(d)<=14-sp-sn:allow.append(d)
   pp=allow
  for d in pp:
   if c<cpad or c>=cpad+4:
    if any(sum(d[i] for i in range(cpad) if K[i][2][j]==-1)>6+4*b[j]+sp-sn
           for j in range(3)):continue
   for kk in range(3):
    fw=sum(d[i]for i in range(cpad)if signs[i][kk]>0)
    bw=sum(d[i]for i in range(cpad)if signs[i][kk]<0)
    if fw-bw!=-4*signs[c][kk] or (signs[c][kk]==0 and fw>(3 if rad[kk]==10 else 4)):
      break
   else:profiles.append((c,d))
  if not any(d[0]==c for d in profiles):
    return 'no class '+nm,None,None,None,None,None
 keys=([('ct',i)for i in range(len(K))]+[('sym',i,j)for i,j in combinations(range(cpad),2)]
   +[('mom',i,j)for i in range(cpad)for j in range(i,cpad)]
   +[('sq',c,i)for c,i in product(range(4),range(cpad))]
   +[('neg',i,j)for i,j in product(range(cpad),range(3))]
   +[('h',k) for k in range(3)])
 def rhs(key):
  tag,*a=key
  if tag=='ct':return K[a[0]][1]
  if tag=='sym':return 0
  if tag=='mom':i,j=a;return 2*sizes[i]*(sizes[j]-int(i==j))
  if tag=='sq':c,i=a;return (2-int(bool(K[i][3]&(1<<c))))*sizes[i]
  if tag=='neg':i,j=a;return sizes[i]*(6+4*K[i][2][j]+(K[i][3]&3).bit_count())
  r=rad[a[0]]
  return 99-19*r+r*r
 def col(key,c,d):
  tag,*a=key
  if tag=='ct':return int(c==a[0])
  if tag=='sym':i,j=a;return d[j]if c==i else -d[i]if c==j else 0
  if tag=='mom':i,j=a;return d[i]*d[j]+(d[j]if c==i else 0)-(d[i]if i==j else 0)
  if tag=='sq':j,i=a;return d[i]if K[c][3]&(1<<j)else 0
  if tag=='neg':
   i,j=a
   v=d[i]if c>=cpad and K[c][2][j]==-1 else 0
   return v+sum(d[h]for h in range(cpad)if K[h][2][j]==-1)if c==i else v
  kk=a[0]
  if signs[c][kk]!=0:return 0
  h=sum(d[i]for i in range(cpad)if signs[i][kk]>0)
  return (h-1)*(h-2)//2
 return K,profiles,keys,rhs,col

def refined(K, profiles):
 N=len(K); cp=12
 assert N==30
 # W sign groups start after 12 core +4 corners +4 caps.
 Wn=[20,22,24,26]
 Wz=[21,23,25,27]
 fixedDneg=28;fixedDzero=29
 nn=[q[1]for q in K]; mask=[q[3]for q in K]
 sg=[q[2]for q in K]
 allprof=[]
 co=Counter()
 for c,d in profiles:
  if cp<=c<cp+4:
   i=c-cp
   p=tuple(nn[j]*int(bool(mask[j]&(1<<i))) for j in range(N))
   allprof.append((c,p))
   continue
  m=mask[c];sp=(m&3).bit_count();sn=(m>>2).bit_count()
  actualNeg=6+4*sg[c][0]+sp
  needfixed=actualNeg-sum(d[i]for i in range(cp)if sg[i][0]==-1)-sn
  if needfixed<0:continue
  for caps in product((0,1),repeat=4):
   if (cp+4<=c<cp+8 and caps[c-cp-4]) or any(caps[j] and mask[cp+4+j]&m for j in range(4)): continue
   W=[]
   for i in range(4):
    p0=2-int(bool(m&(1<<i)))-(mask[cp+i]&m).bit_count()\
             -sum(caps[j]for j in range(4)if mask[cp+4+j]&(1<<i))
    W.append(p0)
   W[1]-=sum(d[6:])
   if min(W)<0:continue
   WT=[]
   capNeg=sum(caps[j]for j in range(4)if sg[cp+4+j][0]==-1)
   for i in range(4):
    WT.append(range(max(0,W[i]-nn[Wz[i]]+int(c==Wz[i])),
                  1+min(W[i],nn[Wn[i]]-int(c==Wn[i]))))
   for neg in product(*WT):
    a=needfixed-capNeg-sum(neg)
    b=14-sum(d)-sp-sn-sum(caps)-sum(W)-a
    if not 0<=a<=nn[fixedDneg]-int(c==fixedDneg) or not 0<=b<=nn[fixedDzero]-int(c==fixedDzero):continue
    # A Wq zero cannot link to another Wq zero in any field, regardless of whether fixed.
    if m==2 and any(sg[c][i]==0 for i in range(3)) and W[1]-neg[1]:
      continue
    # A variable/otherwise fixed Wq zero member also cannot be a Wq common zero's link mate.
    if c==Wz[1] and sum(d[j]for j in range(6,cp)if any(sg[j][i]==0 for i in range(3))):
      continue
    dd=tuple(d)+tuple(int(bool(m&(1<<i)))for i in range(4))+tuple(caps)+\
      tuple(u for i in range(4)for u in (neg[i],W[i]-neg[i]))+(a,b)
    assert sum(dd)==14
    allprof.append((c,dd))
 return allprof

def refine_rows(K, ph):
 nn=[x[1] for x in K]
 vi=[i for i,n in enumerate(nn) if n]
 keys=([('ct',i) for i in vi]
       +[('sym',i,j) for i,j in combinations(vi,2)]
       +[('mom',i,j) for i in vi for j in vi if i<=j])
 def rhs(key):
  typ,i,*a=key
  if typ=='ct':return nn[i]
  if typ=='sym':return 0
  j=a[0]
  return 2*nn[i]*(nn[j]-int(i==j))
 def dot(y,c,d):
  out=y.get(('ct',c),0)
  nnz=[i for i in vi if d[i]]
  for i in nnz:
   if i!=c:
    out+=y.get(('sym',min(c,i),max(c,i)),0)*d[i]*(1 if c<i else -1)
   if c<=i:out+=y.get(('mom',c,i),0)*d[i]
   out+=y.get(('mom',i,i),0)*d[i]*(d[i]-1)
  for i,j in combinations(nnz,2):out+=y.get(('mom',i,j),0)*d[i]*d[j]
  return out
 return keys,rhs,dot

cap=(0,0,1,0)
whole=list(coarse(0,1))
assert len(whole)==55 and len(set(whole))==55
scopes=[z for z in whole if tuple(zip(z[:3],z[3:6]))==tuple(sorted(zip(z[:3],z[3:6])))]
assert len(scopes)==37

fname=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("farkas.json")
raw=json.loads(fname.read_text())
cover={tuple(z[0]):z[1:] for z in raw}
assert len(raw)==len(cover)==37 and set(cover)==set(scopes)
mode=Counter()
stats=[]
for z in scopes:
 kind,n0,n1,rhsval,yy=cover[z]
 assert kind in ('base','refined')
 K,profiles,keys,rhs,col=model(0,1,cap,z)
 assert n0==len(profiles)
 y={ast.literal_eval(k):int(v) for k,v in yy.items()}
 assert all(type(v) is int for v in y.values())
 if kind=='base':
  def dot(y,c,d):return sum(v*col(k,c,d)for k,v in y.items())
 else:
  profiles=refined(K,profiles)
  keys,rhs,dot=refine_rows(K,profiles)
 assert n1==len(profiles) and set(y)<=set(keys)
 v=sum(c*rhs(k) for k,c in y.items())
 assert v<0 and v==int(rhsval)
 least=min(dot(y,c,d)for c,d in profiles)
 assert least>=0
 mode[kind]+=1
 stats.append((kind,n0,n1,v,least))
 print(z,kind,n0,n1,v,least)
assert mode=={'base':31,'refined':6}
print('complete coverage',mode, 'total coefficient columns',sum(x[2] for x in stats))
