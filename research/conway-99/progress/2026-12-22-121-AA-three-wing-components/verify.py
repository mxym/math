import itertools as I
from functools import lru_cache
from collections import Counter
import json
def model(j,eo=None):
 F=[]
 def poss(d,sg):return [2] if sg else ([abs(d)] if d else [0,2])
 for x,y,z in I.product((-1,0,1),repeat=3):
  for s,t in I.product((-1,0,1),repeat=2):
   if s*t or (s and not x==y==-s) or (t and not x==z==-t): continue
   l=-x-y-4*s;m=-x-z-4*t
   for a,b in I.product(poss(l,s),poss(m,t)):
    F.append((x,y,z,s,t,l,m,a,b))
 R=[]
 for typ,i,k in I.product(range(2),(-1,1),(-1,1)):
  # type0 Y_i; type1 R_{pi i}; s-dark at Y i, t-dark at R k
  l=(k-i)//2 if typ==0 else (i-k)//2
  for a in ([1,3] if l else [0,2]):R.append((typ,i,k,l,a))
 # Retain numbered coordinates for reproducibility; unused structural-shell rows are zero.
 n=len(F)+len(R);eq=[([0]*n,0) for _ in range(49)];le=[([0]*n,0) for _ in range(2)]
 for ind,(ax,ss,tt) in enumerate(I.product(range(2),(-1,1),(-1,1)),10):
  row=[0]*len(F)+[int((h,i,k)==(ax,ss,tt)) for h,i,k,L,a in R]
  eq[ind]=(row,j if ss!=tt else 6-j)
 return F,R,eq,le
@lru_cache(None)
def choose(sgn,n):return list(I.combinations(tuple(sgn),n))
def degrees(s,l,a):return [((a+l)//2,(a-l)//2)]
@lru_cache(None)
def masks(l,a,d):
 return [tuple(p+n) for p in choose(tuple(range(d,d+3)),(a+l)//2) for n in choose(tuple(range(d+3,d+6)),(a-l)//2)]

def exact(E,j,t,dual):
 F,R,eq,le=model(j,t)
 small=[[0]*12 for _ in range(12)]
 def link(i,k):small[i][k]=small[k][i]=1
 for off in (0,6):
  for i,k in I.product(range(3),repeat=2):
   if i!=k:link(off+i,off+3+k)
 assert all(sum(a)==2 for a in small) and sum(u*v for u,v in zip(small[0],small[1]))==1
 for i,k in E:link(i,6+k)
 assert all(small[i][k]==small[k][i] for i,k in I.product(range(12),repeat=2))
 cp={(i,k):2-small[i][k]-sum(a*b for a,b in zip(small[i],small[k])) for i,k in I.combinations(range(12),2)}
 if min(cp.values())<0:return 'core'
 fixed=[0]*(len(F)+len(R));a3=[]
 for h in range(12):
  sgn=1 if h%6<3 else -1;ct=6 if h<6 else 0;k=sum(small[h][ct:ct+3]);n=sum(small[h][ct+3:ct+6]);l=k-n
  v=(-sgn,-sgn,sgn-l,sgn,0,-2*sgn,l,2,k+n) if h<6 else (-sgn,sgn-l,-sgn,0,sgn,l,-2*sgn,k+n,2)
  assert v in F
  fixed[F.index(v)]+=1;a3.append(v[:3])
 args=[]
 def place(typ,u,v,cell):
  union=u+v
  if any(cp[tuple(sorted((h,k)))]==0 for h,k in I.combinations(union,2)):return
  if any(sum(small[i][k] for k in union)>1 for i in union):return # no two edges on same neighbor in row
  for sites,op in ((u,v),(v,u)):
   if not ('f'==typ and len(sites)==2 and (sites[0]%6<3)==(sites[1]%6<3)):continue
   sid=sites[0]%6<3
   if any(any(small[k][i] for i in range(sites[0]//6*6+(0 if sid else 3),sites[0]//6*6+(3 if sid else 6))) for k in op):return
  args.append((typ,cell,u,v))
 for i in range(6):
  for k in range(6):
   if (i<3)==(k<3):place('x',(i,),(k+6,),-1)
 for cell,(typ,i,k,l,a) in enumerate(R):
  active=i if typ==0 else k
  for dark in range((0 if active==1 else 3),(3 if active==1 else 6)):
   for pas in masks(l,a,6 if typ==0 else 0):
    place('y' if typ==0 else 'z',(dark,) if typ==0 else pas,pas if typ==0 else (dark+6,),len(F)+cell)
 for cell,(x,y,r,c,d,l,m,a,b) in enumerate(F):
  if c or d:continue
  for u in masks(l,a,0):
   for v in masks(m,b,6):place('f',u,v,cell)

 n=len(args);M=[];H=[];b=[];w=[]
 for rs,dst,rhs in [(eq,M,b),(le,H,w)]:
  for a,tgt in rs:
   dst.append([int(a[cell]) if cell>=0 else 0 for typ,cell,u,v in args]);rhs.append(int(tgt-sum(v*z for v,z in zip(a,fixed))))
 for h in range(12):
  for tt in 'xyz':
   M.append([int(ty==tt and h in u+v) for ty,cell,u,v in args]);b.append(2)
 for (h,k),need in cp.items():
  p=[int(h in u+v and k in u+v) for ty,cell,u,v in args];M.append(p);b.append(need)
  if need>=2:
   for tt in 'yz':
    v=[int(p[col] and arg[0]==tt) for col,arg in enumerate(args)]
    if any(v):H.append(v);w.append(1)
 for h in range(12):
  x,y,r=a3[h]
  for ax,tgt in enumerate((2*(y+r),2*x,2*x)):
   a=[0]*n
   for col,(tt,ce,u,v) in enumerate(args):
    if h not in u+v:continue
    if tt=='f':a[col]=2*F[ce][ax]
    if (tt,ax)==('z',1):a[col]=-R[ce-len(F)][1]
    if (tt,ax)==('y',2):a[col]=-R[ce-len(F)][2]
   M.append(a);b.append(tgt-2*sum(a3[k][ax]*small[h][k] for k in range(12)))
 for i,arg in enumerate(args):
  if arg[0]=='x':
   a=[0]*n;a[i]=1;H.append(a);w.append(1)
 return F,R,args,M,b,H,w
def profile(E,dual,newprices):
 F,R,args,M,b,H,w=exact(E,4,0,None)
 ids=list(range(10,18))+list(range(49,len(M)));aa=[M[k]for k in ids];bb=[b[k]for k in ids]
 assert all((k<18)==(v[0]=='x')for k,v in enumerate(args))
 assert H[-18:]==[[int(i==k) for i in range(len(args))]for k in range(18)]
 extra=[];homo=[]
 for ty,wing in enumerate(('z','y')):
  for cls in range(4):
   row=[]
   for g,ce,u,v in args:
    flag=0
    if g==wing:
     _,i,k,l,a=R[ce-len(F)]
     flag=(i==k and a==2 and cls==(0 if i>0 else 1))or(i!=k and a==3 and cls==(2 if l>0 else 3))
    row.append(int(flag))
   extra.append(row)
  for s in [-1,1]:
   homo.append([int(g=='f' and sum((1 if h%6<3 else -1)==s for h in (u,v)[ty])==2 and F[ce][(2,1)[ty]]==s) for g,ce,u,v in args])
 gateprice=[]
 for ty,wing in enumerate(('z','y')):
  for s in (-1,1):
   row=[]
   for g,ce,u,v in args:
    z=0
    if g=='f' and sum((1 if h%6<3 else -1)==s for h in (u,v)[ty])==2:z=1+s*F[ce][(2,1)[ty]]
    if g==wing:
     _,i,k,l,a=R[ce-len(F)]
     if i==k==-s and a==0:z=-2
    row.append(z)
   gateprice.append(row)
 eql=aa+extra;lim=len(eql)+len(H)-2-18+4;rows=eql+H[2:-18]+homo+gateprice+H[-18:];nr=len(eql)

 rhs=bb+[0,0,1,1]*2+w[2:-18]+[1]*4+[0]*4+w[-18:]
 bad=[]
 for g,ce,u,v in args:
  flag=False
  if g in 'yz':
   q,c=(u,v) if g=='z' else(v,u)
   if len(q)==3:
    s=1 if sum(i%6<3 for i in q)==2 else -1
    t=4 if s==1 else 0
    flag=t not in [i%6 for i in q] or c[0]%6==t
  bad.append(int(flag))
 price=[[0,1],[1,-1],[2,-1],[3,1],[8,2],[9,-1],[13,2],[16,2],[19,2],[20,2],[21,-1],[25,2],[28,-1],[29,-2],[30,2],[32,-2],[33,2],[35,-2],[36,2],[40,-1],[41,-2],[42,2],[49,-2],[60,2],[61,2],[62,-2],[64,-2],[69,2],[70,2],[71,-2],[73,-2],[77,-2],[78,-2],[79,2],[81,2],[87,-2],[90,-2],[91,-2],[92,2],[94,2],[113,1],[115,1],[116,1],[118,1],[119,-1],[121,-1],[125,-1],[127,-1],[128,-1],[129,-1],[140,1],[141,1]]
 assert all(i<nr or v>=0 for i,v in price)
 assert sum(v*rhs[i]for i,v in price)==0
 assert all(sum(v*rows[i][k]for i,v in price)>=4*z for k,z in enumerate(bad))
 return F,R,args,rows,nr,rhs,[sum(v*rows[i][k]for i,v in price)for k in range(len(args))]

from itertools import product,permutations,combinations
from collections import Counter,defaultdict
import math,sys
def sg(t):return 1 if t%4<2 else -1
def ds(i):return 1 if i%6<3 else -1
def zzz(i):return (i%6+3)%6
def bit(n):return tuple(i for i in range(n.bit_length())if n>>i&1)
def mm(h):return sum(1<<i for i in h)
def Ks(t):
 res=[]
 for q,r in product(permutations(range(2)),repeat=2):
  for z in permutations(range(4)):
   if sum(sg(z[i])!=sg(i)for i in range(2))!=t:continue
   S=[0]*12
   def link(i,k):S[i]|=1<<k;S[k]|=1<<i
   for i in range(2):link(i,2+i);link(4+i,6+q[i]);link(8+i,10+r[i])
   for i in range(4):link(i,4+i);link(i,8+i);link(i+4,z[i]+8)
   reached={0};prev=set()
   while reached!=prev:prev=set(reached);reached|={h for i in prev for h in bit(S[i])}
   if len(reached)!=12:continue
   pair={(i,k):2-(S[i]>>k&1)-(S[i]&S[k]).bit_count()-(i//4==k//4)for i,k in combinations(range(12),2)}
   if min(pair.values())<0:continue
   res.append((S,pair,z))
 return res
def assign(S,pair,z,j,mode):
 # mode=0 C has passive Z, mode=1 D passive Y.
 activeW=1+mode;passiveW=2-mode
 acts=list(range(4))+list(range(4*activeW,4*activeW+4))
 possibles=[]
 zy=list(z) if mode else [z.index(i)for i in range(4)]
 mism=[i for i in range(4)if sg(i)!=sg(zy[i])]
 for high in ((mism if j==1 else [None])):
  pas=[]
  for i in range(4):
   base=(0 if sg(i)==-1 else 3)
   if i not in mism:pas.append([()]);continue
   if i!=high:pas.append([(base+x,)for x in range(3)]);continue
   odd=0 if sg(i)==1 else 4
   ma=zzz(odd);pas.append([(odd,ma,h)for h in range(base,base+3)if h!=ma])
  for ps in product(*pas):
   b=[2]*6;init=[0]*12
   for i,pp in enumerate(ps):
    init[4*passiveW+i]=mm(pp)
    for h in pp:b[h]-=1
   if min(b)<0:continue
   opts=[]
   for sign in (1,-1):
    R=[i for i in acts if (sg(i)if i>=4 else -sg(i))==sign];hs=range(0 if sign==1 else 3,3 if sign==1 else 6)
    opts.append([(R,h)for h in product(hs,repeat=4)if all(h.count(o)==b[o]for o in hs)])
   for l,r in product(*opts):
    masks=init.copy()
    for rr,hh in (l,r):
     for i,h in zip(rr,hh):masks[i]=1<<h
    words=tuple(mm([u for u,m in enumerate(masks)if m>>h&1]) for h in range(6));assert all(v.bit_count()==2 for v in words)
    if any(sum(w==v for w in words)>pair[bit(v)]for v in set(words)):continue
    edges=tuple(mm([i for i in range(6)if ds(i)!=ds(h)and i%3!=h%3])for h in range(6))
    if any((words[h]&words[k]).bit_count()+(edges[h]&edges[k]).bit_count()+(edges[h]>>k&1)>2 for h,k in combinations(range(6),2)):continue
    if any((S[i]&w).bit_count()+(masks[i]&edges[h]).bit_count()+int(w>>i&1)>2 for i in range(12)for h,w in enumerate(words)):continue
    # For passive exception, active parents at X and opposite wing are the omitted majority label and the odd dark's antipode, each once.
    if high!=None:
     p=4*passiveW+high;s=sg(high);odd=0 if s==1 else 4
     c=masks[p].bit_count()
     near=bit(S[p]);act=[j for j in near if j//4!=passiveW];assert len(act)==2
     req=(7 if s==-1 else 56)&~masks[p];req|=1<<zzz(odd)
     if (masks[act[0]]|masks[act[1]])!=req:continue
    possibles.append((tuple(masks),words))
 return possibles


sym=[]
for flip,swap in product(range(2),repeat=2):
 for orig in permutations(range(2)):
  pp=tuple( ((q//2)^flip)*2+orig[q%2] for q in range(4))
  ns=tuple(4*(k if not swap or not k else 3-k)+pp[t]for k in range(3)for t in range(4))
  ds0=tuple((6*((d//6)^swap)+3*(((d%6)//3)^flip)+(d%3 if not flip or d%3==2 else 1-d%3)) for d in range(12))
  sym.append((ns,ds0))
def cs(s,ns):
 v=[0]*12
 for i in range(12):v[ns[i]]=mm(ns[k] for k in bit(s[i]))
 return tuple(v)
def ch(w,ns,dd):
 v=[0]*12
 for i,row in enumerate(w):
  v[dd[i]]=mm(ns[k]for k in bit(row))
 return tuple(v)
def repk(s):return min(cs(s,ns)for ns,dd in sym)
def repw(s,w):
 rs=min(cs(s,ns)for ns,dd in sym)
 return min(ch(w[0]+w[1],ns,dd)for ns,dd in sym if cs(s,ns)==rs)


# Exact Case-31 independent column reconstruction. All real multiplicities are nonnegative integers.
from functools import cache
from collections import defaultdict
import json,zlib,base64
DARK=[mm(j for j in range(12)if (i//6==j//6 and ds(i)!=ds(j)and i%3!=j%3)or (i%6 in (0,4)and abs(i-j)==6))for i in range(12)]
pairs=list(combinations(range(12),2))
@cache
def common0():
 F,R,G,O,nr,rhs,z=profile(((0,0),(4,4)),[],[])
 X=[];Z={};near={};other=[]
 for k,(g,c,u,v)in enumerate(G):
  val=mm(u+v)
  if g=='f':
   X.append((k,val,F[c][:3],mm(h for h in range(12)if (val&DARK[h]).bit_count()+(val>>h&1)>=2)))
  else:
   key=(g,-99,-99,val)if g=='x' else (g,R[c-len(F)][1],R[c-len(F)][2],val)
   assert key not in Z;Z[key]=k;near[k]=(g,-1 if g=='x'else R[c-len(F)][4])
 return F,R,G,O,nr,rhs,z,X,Z,near
def combine0(s,p,z):
 ca=assign(s,p,z,1,0);da=assign(s,p,z,1,1)
 res=[]
 for c,ww in ca:
  for d,uu in da:
   w=ww+uu;U=tuple(v+(b<<6)for v,b in zip(c,d))
   if any((w[i]&w[h]).bit_count()+(DARK[i]&DARK[h]).bit_count()+(DARK[i]>>h&1)>2 for i in range(6)for h in range(6,12)):continue
   if any((U[a]&U[b]).bit_count()>p[a,b]for a,b in pairs):continue
   if any((s[a]&w[h]).bit_count()+(U[a]&DARK[h]).bit_count()+(U[a]>>h&1)>2 for a in range(12)for h in range(12)):continue
   res.append((ww,uu))
 return res
def replay(s,p,z,ws,sol):
 F,R,G,O,nr,rhs,face,X,Z,near=common0()
 w=ws[0]+ws[1];U=[mm(h for h in range(12)if w[h]>>a&1)for a in range(12)]
 fix=[]
 for i,m in enumerate(U):
  k=Z[(('x',-99,-99,m) if i<4 else (('y',sg(i),sg(z[i%4]),m)if i<8 else ('z',sg(z.index(i%4)),sg(i),m)))]
  assert face[k]==0;fix.append(k)
 spec={}
 for i in range(4,12):
  off=6 if i<8 else 0;rz=(U[i]>>off)&63
  if rz.bit_count()==3:
   odd=0 if sg(i)==1 else 4;rest=next(h for h in bit(rz)if ds(h)==-sg(i)and h!=zzz(odd))
   own=next(h for h in bit(s[i])if i//4==h//4)%4
   paired=z[own]if i<8 else z.index(own)
   spec[i]=(63<<off,0 if sg(own)!=sg(paired)else 1<<(off+zzz(rest)))
 cd=[2-(DARK[a]>>b&1)-(DARK[a]&DARK[b]).bit_count()-(w[a]&w[b]).bit_count() for a,b in pairs]
 need=[2-(U[a]>>h&1)-(s[a]&w[h]).bit_count()-(U[a]&DARK[h]).bit_count()for a in range(12)for h in range(12)]
 dt=[(a,b)for a,b in pairs if p[a,b]>(U[a]&U[b]).bit_count()]
 fp=[p[a,b]-(U[a]&U[b]).bit_count()for a,b in dt]
 block=mm(h for h in []) # no assumptions on fractionality or hidden solver.
 n=len(dt);oldR=[v-sum(row[i]for i in fix)for v,row in zip(rhs,O)]
 rhs2=fp+need+oldR[:nr]+cd+oldR[nr:]
 if sol[0]=='local':q=[0]*len(rhs2);islocal=True
 else:
  assert sol[0]=='ok';q=[0]*len(rhs2)
  for i,v in sol[1]:q[i]=v
  assert min(q[n+144+nr:])>=0;islocal=False
 qold=q[n+144:n+144+nr]+q[n+144+nr+66:]
 qG=[sum(c*row[i]for c,row in zip(qold,O)if c)for i in range(len(G))]
 lo=0;badpairs=[(1<<a|1<<b)for (a,b),t in zip(pairs,cd) if not t]
 f=[]
 for k,v,axis,bb in X:
  if face[k] or any(v&at==at for at in badpairs):continue
  if any((v&m).bit_count()>2 for m in U) or any((v&DARK[h]).bit_count()+(v>>h&1)>2 for h in range(12)):continue
  hit=bit(v);sat=mm(a for a,m in enumerate(U)if (m&v).bit_count()>=2);pall=mm(h for h in range(12)if (DARK[h]&v).bit_count()+(v>>h&1)>=2)
  # precompute number in each of six named coordinates.
  t0=qG[k]+sum(q[n+144+nr+t] for t,(a,b) in enumerate(pairs)if v>>a&v>>b&1)
  f.append((v,axis,pall,sat,hit,t0))
 for ii,(a,b)in enumerate(dt):
  pm=1<<a|1<<b;cc=mm(t for t in range(12)if (pm>>t&1)+(s[t]&pm).bit_count()>=2);fx=mm(h for h in range(12)if not need[12*a+h] or not need[12*b+h])
  ud=U[a]|U[b];zd=U[a]&U[b]
  # If a dark h already uses two common neighbors in P, it cannot use any more via the candidate's word.
  grouped=[([t for t in (a,b)if t//4==g],g)for g in range(3)]
  sgreq=[(len(lst),sum(sg(t)*(1 if g==0 else -1)for t in lst))for lst,g in grouped]
  count=0
  for v,ax,pall,sat,hit,t0 in f:
   if v&fx or ud&pall or sat&(s[a]|s[b]|pm):continue
   if any((v>>h&1)or (DARK[h]&v)for h in bit(zd)):continue
   if any(U[h]&v for h in bit(cc)):continue
   if any(abs(2*ax[g]-tot)>2-nn for g,(nn,tot)in enumerate(sgreq)):continue
   if any(h in spec and (v&spec[h][0])&~spec[h][1] for h in (a,b)):continue
   count+=1
   lo=min(lo,t0+q[ii]+sum(q[n+12*a+h]+q[n+12*b+h]for h in hit))
  if not count:
   if islocal:assert sol[1]==['row',a,b];return
   # A numeric Farkas model would have returned before building the chart.
   assert False,('missing physical candidates',a,b)
 assert not islocal
 for k,(g,h) in near.items():
  if face[k] or(g=='x'and k in fix)or(g!='x'and h==2):continue
  lo=min(lo,qG[k])
 # The variables count the 48 remaining F plus 24 remaining near sites, at most 120.
 assert sum(x*y for x,y in zip(q,rhs2))<120*lo,(lo,sum(x*y for x,y in zip(q,rhs2)))
def main():
 allK=Ks(1);assert len(allK)==26
 expected={0:([0,3],16,4),1:([1,2],14,4),4:([4,7,8,11],138,69),5:([5,6,9,10],82,41),12:([12,13,15,18,19,22,24,25],328,328),14:([14,21],564,147),16:([16,23],398,104),17:([17,20],238,63)}
 for i,(is0,n,num)in expected.items():
  if ONLY and i not in ONLY:continue
  s,p,z=allK[i];assert [ii for ii,(v,*_)in enumerate(allK)if repk(v)==repk(s)]==is0
  ws=combine0(s,p,z);assert len(ws)==n,(i,len(ws),n)
  keys={};
  for k,w in enumerate(ws):keys.setdefault(repw(s,w),k)
  assert len(keys)==num
  data=json.loads(zlib.decompress(base64.b85decode(PACK[i])))
  assert {int(k)for k in data}==set(keys.values())
  for k in keys.values():
   skip={5:{4,8,12},16:{11,16,64}}.get(i,set())
   if k in skip:assert data[str(k)][0]=='open';continue
   try:replay(s,p,z,ws[k],data[str(k)])
   except AssertionError as ex:raise AssertionError((i,k,str(ex))) from ex
  print('exact',i,is0,n,num,flush=True)
 print('PASS: verified marked placement groups',sorted(ONLY) if ONLY else 'all eight')

from pathlib import Path
PACK={int(k):v for k,v in json.loads(''.join(Path(__file__).with_name(f'prices-{idx}.txt').read_text().strip() for idx in range(4))).items()}
ONLY=[]

def project(s,z,ws):
 w=ws[0]+ws[1];U=[mm(h for h in range(12)if w[h]>>a&1)for a in range(12)]
 cnt=[[sum(1 for st in range(4*g,4*g+4) if U[st]>>h&1)for g in range(3)]for h in range(12)]
 ex={(i//4,sg(i))for i in range(4,12) if U[i].bit_count()==4}
 return (U,cnt,ex)
def conj(s,z,ws,ns,ds0):
 kk=cs(s,ns); w=ch(ws[0]+ws[1],ns,ds0); zz=tuple(next(h-8 for h in bit(kk[4+i])if 8<=h)for i in range(4))
 return (kk,zz,(w[:6],w[6:]))
def two(A,B):
 s,z,ws=A;t,v,ww=B
 U,a,x=project(s,z,ws); V,b,y=project(t,v,ww)
 if x&y:return
 assert len(x|y)==4
 if any((U[i]&V[k]).bit_count()>2-(i//4==k//4) for i in range(12)for k in range(12)):return
 if any(U[i]==V[k]for i in range(4)for k in range(4)):return
 arr=ws[0]+ws[1];brr=ww[0]+ww[1]
 if any((arr[h]&arr[l]).bit_count()+(brr[h]&brr[l]).bit_count()+(DARK[h]&DARK[l]).bit_count()+(DARK[h]>>l&1)>2 for h,l in pairs):return
 rem=[[2-u-v for u,v in zip(a[h],b[h])]for h in range(12)]
 if min(min(c)for c in rem)<0:return
 # Six double-parent signs on the third component.
 slots=[[(h%6) for h in range(6*mac,6*mac+6)if ds(h)==sr for _ in range(rem[h][wing])]for wing in range(3)for sgn in(1,-1)for mac in(0,1)for sr in [(-sgn if wing==0 or (wing,mac)in[(1,1),(2,0)]else sgn)]]
 if any(len(r)!=2 for r in slots):return
 return slots
def search(ledger):
 Z=[]
 for k,idx in ledger.items():
  s,p,z=Ks(1)[k];bb=combine0(s,p,z)
  for r in idx:Z.append((k,r,(s,z,bb[r])))
 oo=[]
 for i,(ki,ri,A)in enumerate(Z):
  for k,r,B in Z[i:]:
   for flip,swp in product(range(2),repeat=2):
    ns,d=sym[4*flip+2*swp];B1=conj(*B,ns,d)
    h=two(A,B1)
    if h:oo.append((ki,ri,k,r,flip,swp,A,B1,h))
 print('2S',len(Z),len(oo),[x[:6]for x in oo][:50],flush=True)
 return oo


def third(oo):
 from collections import Counter
 hist=Counter();control=[]
 for ki,ri,k,r,flip,swp,A,B,slots in oo:
  s1,z1,w1=A;s2,z2,w2=B;U1,_,_=project(*A);U2,_,_=project(*B);xseen=set(U1[:4]+U2[:4]);count=0
  factors=[list(set(permutations(v)))for v in slots]
  for ls in product(*factors):
   U=[0]*12
   for j,v in enumerate(ls):
    wing=j//4;sig=j//2%2;mac=j%2
    for n,h in enumerate(v):U[4*wing+2*sig+n]|=1<<(h+6*mac)
   if any(t in xseen for t in U[:4])or len(set(U[:4]))!=4:continue
   if any((U[a]&U[b]).bit_count()>1 for a,b in pairs if a//4==b//4):continue
   if any((U[i]&W[t]).bit_count()>2-(i//4==t//4)for i in range(12)for t in range(12)for W in(U1,U2)):continue
   W=tuple(mm(i for i in range(12)if U[i]>>h&1)for h in range(12))
   ws=w1[0]+w1[1];ww=w2[0]+w2[1]
   W36=tuple(ws[h]|ww[h]<<12|W[h]<<24 for h in range(12))
   if any((W36[a]&W36[b]).bit_count()+(DARK[a]&DARK[b]).bit_count()+(DARK[a]>>b&1)>2 for a,b in pairs):continue
   hist['darkcode']+=1
   for i,(s,p,z) in enumerate(Ks(2)):
    if any((U[a]&U[b]).bit_count()>p[a,b]for a,b in pairs):continue
    if any((s[a]&W[h]).bit_count()+(U[a]&DARK[h]).bit_count()+(U[a]>>h&1)>2 for a in range(12)for h in range(12)):continue
    hist['geom']+=1;count+=1;control.append((ki,ri,k,r,flip,swp,i,U,s1,s2,s,W36))
  print('THIRD',ki,ri,k,r,flip,swp,count,flush=True)
 print('TOT',dict(hist),flush=True)
 return control

def rm7(a):
 a=[[int(v)%7 for v in row]for row in a];n=len(a);rank=0
 for j in range(n):
  k=next((k for k in range(rank,n)if a[k][j]),None)
  if k is None:continue
  a[k],a[rank]=a[rank],a[k];u=a[rank];t=pow(u[j],-1,7);u=[v*t%7 for v in u];a[rank]=u
  for i in range(rank+1,n):
   t=a[i][j]
   if t:a[i]=[(a-b*t)%7 for a,b in zip(a[i],u)]
  rank+=1
 return rank
def form(r):
 ki,ri,k,r0,flip,swp,i,U,s1,s2,s,W36=r;n=51;a=[[0]*51 for _ in range(n)]
 def edge(i,j):a[i][j]=a[j][i]=1
 for u,v in combinations(range(3),2):edge(u,v)
 for o,t in enumerate((s1,s2,s)):
  for i,ww in enumerate(t):
   edge(3+o*12+i,i//4)
   for j in bit(ww):edge(3+o*12+i,3+o*12+j)
 for h,ww in enumerate(W36):
  for j in bit(ww):edge(39+h,3+j)
  for k in bit(DARK[h]):edge(39+h,39+k)
 return a


def fails_psd(a):
 from math import gcd
 n=len(a);m=[[27*(i==j)-9*a[i][j]+1 for j in range(n)]for i in range(n)]
 assert all(m[i][j]==m[j][i]for i,j in combinations(range(n),2))
 for step in range(n):
  d=[m[i][i]for i in range(len(m))]
  if min(d,default=0)<0:return step,'negative'
  # Any zero diagonal of a PSD matrix has an identically zero row.
  if any(v==0 and any(m[i])for i,v in enumerate(d)):return step,'zero-off'
  s=next((i for i,v in enumerate(d)if v>0),None)
  if s is None:return False
  ix=[i for i in range(len(d))if i!=s];p=d[s]
  m=[[p*m[i][j]-m[i][s]*m[s][j]for j in ix]for i in ix]
  gg=0
  for row in m:
   for v in row:gg=gcd(gg,v)
  if gg>1:m=[[v//gg for v in row]for row in m]
 return False
WIT="c-rk<S(4+(4ZX{JlMw*O>S6mTj`?Vh!<TUQ?&g|_EvZbAwWtd-9V+b=(kmbzfCu2efBgA20mAa%-|!3mgbAh*XudijAx!g48j%2g5&=#l!B3o@KTgv`K=czv7~e+t*Zlf%eV6&6`GU5$9JjZgmN!_Ru-wGApYv~-Up(J2{~X8V>T(-lecJSEy$y)t{+9E7$GhjB^kch9^zZa6Ob_m#36|fyzl6r+qiydz|0ddBGtu!XqF=|o^M{%*{+#xIz;3K>G5o#$`_CW$_$PGB|2=kiT-k3eSCBu%?%408uBZK>etVQ%*)E6WDg4G?T?w;shG#})n!kqSvrg~>r}^4^^KJRSQ(#ucZ2jJkFS<t!+HueNBvNQ&zOsP|-MHV{ua`0V1+#ULwKH7oY=Lw!x#dF!X8a4!h=?zLzslg<@7u4ZN0+;3gK`7CU+t_<;L-|Rj}CJ4_c$$I)clDKOPhaAvysi#wp<P5JmgA1^=R(q=;rH`5CY{yDI0Ufv5cHN+ZN<#L2mv^-j=g%3gk|Z>rvSlbonM|;EEUP3u$}WZh^Gle|o}koAbQo@+d7B1aj(lO72jBn(q+D+{p#UN&<Oy&S^f03vyGoxj^m)Z<&AO<4qc7v$xz?B|GP|w+!TNU?`Gx?pAdic+WAEom;MF+;R(kEjBk!Ifff?{iuQ5rFfv<cs`nF02<<fBCFi2Eyr+y+4Z=avq)xv9JPkHdj@0lawRa;<w~|&m6%Px!`aq*w#3}0aF3aDBrC%d!lC*r7`lA2;c|Hz2aF@}e90cc1#UiW(%L9-krjqLlFq1PuQ)9KhV(e4R}trv>$Cc?8<L&Ua<iN}K{(5It;8hollZBqdc|zuNM?X~7M$(q4jY^7Q{J*?2DusD4B^`W<w{&mqwvLRn*2$&zVj&jyP@ZV0D@NvjI&?uO%5zsT_&9?kd*&8@Qhb3Cml^r{v_L7Aa@sXhtm}CJBKtGU{wsxEY9UAr;%LXR)w2~97tZ;gqyOroI7FXT;O&SZtNc7?DHv4c`!^9fwMF2G@1*BQq53$N+cz-OX8tmJwuWFGNWhgF3`ItJ{Y#Z?Fb1n$IS205+6vO;^$HVznkK6%83%@Kk1pc{2uKI;{J6<4oqFjI)EcRAwg6I7Nf5@Fnl-d$@jx79Zh>qe@LNOs?flZgFYPSYB<6QIgvaH2IFpI!|}$$YIpCZLHUmM=2unGR#l;-Kmm1+E~y^x^=<-`ZwK4sk}AB003{5rO2%+5Vt7u*a8ZB~$i1onCA?*wxBPknl(4xPdZNQU9RRk|lZ)z;hzOb^0+AxyKx&N$?opvc1YQ$?J0cVkB9yiW{Kr<^8QZfa<X}d>J!bMKbJATX(ZXz=lyjW<sO!;5c=d+~7mm0+(@YyV8OsrPU}x;jRBWIV#DqE}I6sog#A|b;C1NQDx)T`kY2}_{rtOp)%b{E#SJg`(`wBqilbsMioOaMrJ{KWr9L}>R<9@`AJbS|ENg)Og;0nN@b(h@ONSG?8r*xcsEFc(8>pJK`_c-wt&<TFnb7~@s;37API)TZb!@`HN4jzf!=xT@PEcNwmPdeN9;dc{&(GF>s2|D$~>g^Aj2^2*M;A)HxPTZx$t<*CICoOY5J0MRpmh7B!!-7KgByg+7?F6-Far=?QdV$;fIZE#WM4Lgiqb$bZwTb3nCoSwmpJ{@5wz89A9L^M96xiJr6y&T{>aqha@oNbRvH)e=s|2H8nJc9%1G<Jl{N$vAy8>}j3=iP$$bB7|FJk(1aQX?Vb6++NudNb9#<?ZqoQkNV)qA2s*OYPAJq3t|yIi%gU%&SeCJ(#m{jie=5(5KxijpLLkWVp4CGq4r>9{jl9G<gFrD<Mp6PonEP2nc%GMMPR4jELtxFRT0Z<%DW%m#O}8(M5`_LnPf3GB)?#{>*kLe$%VL?D<6Npnnfb3O>*cul>{&2X)RGH^TTBT&r*(%K61G$?z?^gc;(xpxk*DF8K%1Y$75amc~+_8JZTpLEFSNZj^+!1-JT8HWRxHdK%k)2MnJa)H}3<OGZ41VtpkUcg#-DD#%0#4^PLdk+XN5sYDOH7QH58OuVOD(FczCM~9#S0AP<bED%S_gb2F#xd;e#NN=RntR1fyw+l16Bty(6?d3|r_@?pW|RTkW1U_q%V^|eq}@B<NLPxi<2X$SrgKhdXGR5bHOOHhL5ZdD+JhKaqX8w6N;z)TI?DO8{8%D^aFmaT3HW{zT|epa5-9>>!~`EFP3+*4J%9_?9t7UN^BZ-MH|vx`+tSk*dgl>s#Wdv?A2syhp?AUHr1VD&NMr$8)}@my#PW6nOexHY!6!!qM_cnp;8sdga{LlPO18lH2T1X9?hDD*NJmwmryO>-&h;9@*y`iA`mtUzBZ*eNS2G`~IOhZ>nV$^Y3Z-u^v*q;0$#ExIp(52Q4`<oC*5*|M0<}Vt3*21<K9>YJimhO6>D=2Nt7jwuTa~e)6S}F;T4^s+$(votQ@w`mxEqAg*1AZqgcGP4sRD`dU3~gQYTnLy5X$q~SW{|>vya6|1GCDp%d_2vdM<ec-GN<^mZ)il)cG}1%S=dSm5JR)sWln48Ei*%4i9Jio>T+^I$wNVA|{e*V&}|=?RgSRO7cWJPmQygMZzR-b0YyAg<}WK|9x4#Y)cDJIcfA!J~<Hc18zMgTP8?AO3{z=jXHhL@o!M)-2UFRw&o=#1Gxu2vL;m`I~hr;w}9)-dme??s=4NG1ZN*9m3Uu!D)S5ACcR{y`pZLxCvi(>8zN0g`5L%g_mn;H$*@LK+2kpUnq{MX4dgDdl5)p)BP%JYm5s_g5WC3#E&Ep?KnwrZn{|$}jh3@b)VTw<J3?-fm4H0fE9qgYLvB}Cl4(gmcXy`iV2}f6C@I(VM5fE=@D6Gc*xi|1mhCvaFQ+lL?5axwwRbAype^O(*?LbEa&&Wm5t#>U7ptZ`{3hFH+)_0ywg#A%jzI0QM!{1lIL6kr!%FoASc!Syc2N){I=V?LNPSii<V;>3!`SXu-yxrpN6cM5qrR(1O@8skN3WrGRkO}*7fyrTRj(vgfp;KxtH9i8dqcC4g<AS>9_5q+w#(fd{UBCH>)@}sn?ngp0=4(*o|1`WQG#pjo^su!D=!b^?rK<MEvD3|c_-Bki>}GJ{Tu<@EiJ;JGRtTtLe;eh7kdMY#yo(#p(X#MA^*9Sd}ooz81{DS1Pp%zs(ypI2^a<8q^;rvZr4Z7P^S8PVeM{PZ6jw2%1K)c2;i>Ic;X#!hD^52cq%HDjp8+MyFORVY=aQ4vURRnQLSuL=7HT!vkYZpPTJxA%q&B*GkQ&S<(<*=N;{*`ogX^A7jCu)157p2lO0vUSS9eel>N}j<Yo4?tt;9WJYjgb7407bot`W2)pGPER5e-6srRtuW0_?>w79G_|FyMJ1#E@zdtk-`n`jkTfN(@(DAFLqUSvbPX-qiL@o>Jwe06MC(7uz(JZPC-X<zh5z=qD~a&Ty5VG6p`E%24mdWQ!UyrjG5+w+ovTPtp;wB}l(V0Pvp-@O8rD|2i$N0{5|EFAv2u<3q$qdBRD&D|62a*}}Us+a6_X3UhlpYW3EbTeVV>nt1ox}>BZHVHY}6%g1)N(wuo9a0joT@3+94Z)K+=B5zfY%RM80Rpyrf^N(E^Z3_if^M^d(cvX8vupU{pflAq5+@uP49H|oc)Eo4zC|##RH|LVxR-O*Wy8bE?PmWhYJwi4<jts9kTLM40d$e8Uc(s3)hbO?QwGW5<%J-wM=|J$Hw|Z1P?C79chqiXZ%I*pSLDzsq>7rVnSDoUAchLQDZ@tWPk_$aa_sudfb9`%vfJ0|@YcFLRugr?bIQ+Q>ht=g-u3y(?}?e_^u!0ufErtZqG#L8RuD=D)+h3Kecxj`8K^zZmz*uk#Lh0l;i?75t>QAvMfK}4Eg=ciYEXmI1+{1rB)t}>@Lv9BR|}8R^f;*;xYgsPQA4{|xD7XDZ!KBnz^&d(YV{tUN8jWn-LNfCdnZOhN&?%HEcY}r61`BkKBXMozn1&wp%-cbB{Xt>ckg;&_C8^@oTdi4H@_jwc0)Fgjs$FX<h7W)Ohaa%<89vUd96o8GLX9|mkbU=;oVfVxnwtVbLBvR+#U5B*=8yV+|Si-Tp<@O$o+gR-6ZlqDUKYy!y)H4bf6uT!I$+xryBus%iO>RiVml}-CA3|&YQ`ik|_|=UQ$NU{lKT9$yT?-GB&ZRS-h^gx`*{Sn`&j7i?`gamb+$a!^PU@g=CW-gk6s+9fCGG@cO{9(|HvXqM@EQ>foax7)B7ZwouV>HDEi1O>qv;sL9RFXcs>FE&fT&aM~iQ&bGaKiWaQa?x`tYE6%|~f9RxL^nhJqteV!H<Q!LBYEmvWGJf(!1h1d%C&BtjJeh?jFRZJ4I1SI?liTdcY;%F!byw;6%S*0u^yc9SR~fKfCMF(M{Ppd`#Ff0_lC}K#T9Vh-i3Ql4lb+|l>SKW-sTAquDX_a9d9QHj5hZf+Ohe@D3b?9rC0{Jd^<jvaaWQ22rc`XEMO?(zu8TU}Ae!J#$Kg4NWkV+eI6ZTw*W)8)HO?-5MyB7An;t++t7iqdK6%<&wW~`_0=$|iuB=ml&Sn2t*tM9sN<&c~XH6J6c?~_+XK_jroD$>&6UbX>r8r0rJ4t<t+b=kFQ`Kt~>a$(n_n32(TOen4*}$#5l8QeExahoQ^}5h2JEStObJtQC=uFBB&N5!oostguwsKFsVmWZDpB`EhfA@u)7YP2MLvTC`!Ov8bGAMWrJ>Hi_?gX~}S>#+LWgvI2uk`cEypme)D~n-xZHhVgNee$IE%KI<^Gbel)+>M$7cT^Mmtz7ooU2E%eV{2OaJ8_maN#usUSB&1_d{^>7M?yGgqs?80C!93i=^d|#k@K7Wh3$05<w)KTN2KEU8bH;*_v=3y`bRO!1!sEf~gTWm_C<Udd^a{#G%vYp`0bE4&q&yUdBy_1c6(_k}9_*2c2H6BgU3Ho7h2as>0LGs?jeGjGtJPdl^%MV$(pOIso1TQAizd^%D(8JHq7cXc!38PDiX+dpeo2jD?0c<`Hve6|>@p4l;0iVta=Wo}gZ1gm&fysPv?m$Od^%UM{f~fwO`44&0}ez`r<fVuz{V7${8&wA@Zj<^p#zVuHNbg6f*vu~h8SYTsWUHDKBv@X5csb4B8l^T>U+*c=_~?^$ndVjCO<aAhJ{I^IA`@|6SByoHRSRY&b(JRv4-0d=hD(D~LDrvm`FzEnK5N4q>sEwF-=wLD^QI@K?ae*H9Hd$tM(CmlLq%?!Hcb^+JiJX#XC89piZ&MH0$oK8xX!j`TObB(ku^+<*{WV%{wZ~<IHp9d7p4GZSx&=O!P#Du*;Lt-*7@%yye>2C;|ZJbjKr5!dqt2bb)ir(yw(hLLXHYw&Nvv&j*a}S~rm%V07A;1K10o-L?f_CGg*f8AG##kr>1a9vU25{t5!sLlCz^`_T^yCK@On<|$TlIH<IomFT-3GW%)0g~~i7sh!ikdVgx(XI&nMnY5Ij`*Pdk}ra)p_NDxgDr|ny};*P~(IG6`@2)C`~iJSH=;Q8&T9b<CD%z$^h=(x~X2^4V_6@w$@Fxe$v(h0=Mfb1-(sJE1g?a3bq)46B|ewsNEn3O3NOcaVAg6fpj4tAiH0AXSb`UUg47R?tlLWIzZi6"
def allthree():
 Z=search({5:[4,8,12],16:[11,16,64]})
 assert len(Z)==10
 d=third(Z);assert len(d)==166
 import base64,zlib,json
 W=json.loads(zlib.decompress(base64.b85decode(WIT)));seen=set();cost=[]
 H=Counter();H7=Counter()
 for rr in d:
  a=form(rr);check=fails_psd(a);assert check,rr[:7];H[check]+=1
  kk=hex(sum(int(a[i][j])<<k for k,(i,j) in enumerate(combinations(range(51),2))))[2:]
  x=W[kk];assert len(x)==51 and all(type(v)==int for v in x)
  g=27*sum(v*v for v in x)-18*sum(x[i]*x[j]*a[i][j] for i,j in combinations(range(51),2))+sum(x)**2
  assert g<0,(g,rr[:7]);seen.add(kk);cost.append(g)
  R=rm7([[3*(i==j)-v+4 for j,v in enumerate(row)]for i,row in enumerate(a)]);H7[R]+=1
 assert set(W)==seen and len(seen)==166
 print("166 explicit integer vectors, range",min(cost),max(cost),flush=True)
 assert H7=={42:2,43:40,44:124},H7
 print('exact negative real forms',dict(sorted(H.items())),'mod7 rank controls',dict(sorted(H7.items())),flush=True)
 print('PASS: all 166 third completions fail PSD; no three-component wing hull in the j=4 A,A case at any rank.')
if __name__=='__main__':
 import sys
 if len(sys.argv)>1:
  if sys.argv[1]=='three':allthree()
  else:ONLY=[int(s)for s in sys.argv[1:]];main()
 else:main();allthree()
