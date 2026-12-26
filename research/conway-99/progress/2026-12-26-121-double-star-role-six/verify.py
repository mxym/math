from itertools import combinations as C,product,permutations
from collections import Counter
import numpy as np
V=list(range(14));lead=98
tip=range(14);pairs=list(C(V,2));PF=[p for p in pairs if p[0]^1!=p[1]]
far={v:14+i for i,v in enumerate(PF)};vd={x:y for y,x in far.items()}
def F(i,j):return far[tuple(sorted((i,j)))]
X=F(0,2)
def mat(S):
 if not S:yield ();return
 a=S[0]
 for j in range(1,len(S)):
  for w in mat(S[1:j]+S[j+1:]):yield ((a,S[j]),)+w
D=np.zeros((15,99),int);D[14,:14]=-1;D[14,lead]=3
for i in V:
 D[i,i]=3;D[i,lead]=-1;D[i,i^1]=-1
 for w,n in far.items():
  if i in w:D[i,n]=-1
def gen():
 cs=[]
 for P in range(4,14):
  rem=[j for j in range(2,7)if j!=P//2]
  for sigs in product((0,1),repeat=4):
   tips=(0,2)+tuple(2*j+s for j,s in zip(rem,sigs));mt=tuple(i^1 for i in tips)
   for yp in mat(tips[2:]):
    ps=[lead,P,X]+[F(i,j)for i,j in yp]
    for wm in mat(mt):
     ns=[P^1,*tips,*[F(P,i)for i in mt],*[F(i,j)for i,j in wm]]
     v=np.zeros(99,dtype=np.int8);v[ps]=1;v[ns]=-1
     assert v.sum()==-11 and sum(abs(v))==21
     cs.append((P,tips,(tuple((0,2)),)+tuple(yp),wm,v))
 return cs
def anchor(cs):
 stages=[]
 for i,(p,t,yp,wm,v)in enumerate(cs[:720]):
  if p==4 and t==(0,2,6,8,10,12) and yp[1:]==((6,8),(10,12)):stages.append(i)
 # complete stabilizer of anchor positives and root flags:
 g=[]
 for sw in (0,1):
  for z in permutations((3,4,5,6)):
   if {tuple(sorted(w))for w in (z[:2],z[2:])}!={(3,4),(5,6)}:continue
   ga=(int(sw),int(not sw),2,*z);g.append([2*ga[i//2]+(i%2)for i in V])
 return [i for i in stages if tuple(sorted(tuple(sorted(w))for w in cs[i][3]))==min(tuple(sorted(tuple(sorted(ga[u] for u in w))for w in cs[i][3]))for ga in g)]
def high(s,v,norm):
 # U array; q=0..4
 ab=np.max(abs(v),axis=1);p=(v>0).sum(1);n=(v<0).sum(1)
 if s==0:
  ok=(norm==0)|(norm>=14);ok&=~((norm<=24)&(ab>1))
  ok&=~(np.isin(norm,(18,26))&(ab<=1));return ok
 if s==1:return (norm>=21)&~((norm==25)&(ab==1))&~((norm==21)&(ab!=1))
 if s==2:return (norm>=22)&(norm!=24)&(norm!=28)
 return norm>=11*s
def pairs0(a,cs,allv,allr):
 f,g=a[4],D[14]+D[a[0]]-a[4]
 cand=np.array([i for i,c in enumerate(cs)if c[0]!=a[0]]);has=int
 for b in [f,g]:
  for T in (allv,allr):
   u0=b.astype(np.int16)+T[cand];u1=b.astype(np.int16)-T[cand];d=(u1*u1).sum(1);s=(u0*u0).sum(1)
   ok=high(0,u1,d)&~np.isin(d,(0,14,16))&high(2,u0,s)
   # verify all +/- one tip shifts and rank-length clipping, when immediately available.
   for i,dt in enumerate(D):
    for sg,base,ms in ((1,u1,1),(-1,u1,1),(-1,u0,1),(1,u0,3)):
     w=base+sg*dt;ns=(w*w).sum(1)
     ok&=high(ms,w,ns)
   cand=cand[ok]
 return cand
def partition(n,mi=3):
 if n==0:yield ();return
 for k in range(mi,n+1):
  for qs in partition(n-k,k):yield (k,)+qs
def gshape():
 for dspec in mat([0,1,2,3]):
  for t0 in range(11):
   for t1 in range(11-t0):
    for w in partition(10-t0-t1):
     ed=[];i=4
     for (z,y),nb in zip(dspec,(t0,t1)):
      row=[z,*range(i,i+nb),y];i+=nb;ed+=list(zip(row,row[1:]))
     for k in w:
      cy=list(range(i,i+k));i+=k
      ed+=list(zip(cy,cy[1:]+cy[:1]))
     assert i==14 and len(ed)==12
     if any((a,b)in[(0,1),(1,0),(0,2),(2,0),(2,3),(3,2)]for a,b in ed):continue
     yield tuple(tuple(sorted(e))for e in ed)
def board(S,u=False):
 for mm in mat(list(range(4,14))):
  mm=set(tuple(sorted(z))for z in mm)
  if mm&set(S):continue
  mo={i:i for i in range(4)}
  for k,(a,b)in enumerate(sorted(mm)):mo[a]=2*k+4;mo[b]=2*k+5
  ed=tuple(sorted(F(mo[a],mo[b])for a,b in S))
  yield ed
def bmap(cs):
 es=list(far.values());F0=dict.fromkeys(es,0);MN=dict.fromkeys(es,0);WM=dict.fromkeys(es,0);PC=[0]*14
 for j,(p,yy,ym,mm,v) in enumerate(cs):
  k=1<<j;PC[p]|=k
  for i in yy:F0[F(p,i)]|=k;WM[F(p,i^1)]|=k
  for a,b in ym:F0[F(a,b)]|=k
  for a,b in mm:MN[F(a,b)]|=k
 return F0,MN,WM,PC
def bits(n):
 while n:
  z=n&-n;yield z.bit_length()-1;n-=z
def testH(H,maps):
 F0,MN,WM,PC=maps;q0=q1=q2=bad=0
 for y in H:
  bad|=F0[y];b=MN[y];q2|=q0&q1&b;q1^=q0&b;q0^=b
 return q1&~q0&~q2&~bad
def mkw(cs):
 WY=[dict.fromkeys(vd,0)for _ in (0,1)];CN=dict.fromkeys(vd,0)
 for j,(p,yt,yp,mm,v)in enumerate(cs):
  bit=1<<j;labels={t:u for u,pair in enumerate(yp)for t in pair}
  for t in yt:
   if t^1!=p^1: # p^1 and t are always nonmate: t on other axes
    e=F(p^1,t);WY[0][e]|=bit;WY[1][e]|=bit
  for a,b in C(yt,2):
   k=labels[a];l=labels[b]
   if k==l:continue
   e=F(a,b)
   for w in (1,2):
    if 3-w in (k,l):WY[w-1][e]|=bit
 return WY
def witness(H,W,allowed=None):
 N=0;A=B=S=0
 for i,e in enumerate(H):
  x,y=W[0][e],W[1][e]
  if allowed is not None:
   t=allowed[i];x&=t;y&=t
  S|=(A&y)|(B&x);A|=x;B|=y
 return S
def genperms(cs):
 lookup={c[-1].tobytes():j for j,c in enumerate(cs)}
 sw=[[2,3,0,1]+list(range(4,14))]
 for i in range(4,14,2):
  g=V.copy();g[i],g[i^1]=g[i^1],g[i];sw.append(g)
 for i in range(4,12,2):
  g=V.copy();g[i:i+4]=[i+2,i+3,i,i+1];sw.append(g)
 v=np.array([c[-1]for c in cs]);out=[]
 for s in sw:
  roots=s+[F(s[i],s[j])for i,j in PF]+[lead]
  ix=[lookup[z.tobytes()]for z in v[:,roots]]
  out.append(np.array(ix,dtype=np.int16))
 return out
from functools import lru_cache
def mask(S):return sum(1<<int(j) for j in S)
BS=[1<<i for i in range(99)]
def bits(v):
 while v:i=v&-v;yield i.bit_length()-1;v-=i
def record(v,c):
 # Far positive/negative supports, since all p and tip adjacency rows are fixed.
 P,N=mask(np.flatnonzero(v[14:98]>0)+14),mask(np.flatnonzero(v[14:98]<0)+14)
 return (P,N,tuple(v[:14]),tuple(vd[y]for y in bits(P|N)))
def records(cs):return [tuple(record(v,c)for v in (c[-1],D[14]+D[c[0]]-c[-1]))for c in cs]
def weak(Recs,ref=True):
 PP=[P for p in Recs for P,N,tip,_ in p];NN=[N for p in Recs for P,N,tip,_ in p];tips=[tip for p in Recs for P,N,tip,_ in p];ff=len(PP)
 S=set().union(*[set(bits(p|n))for p,n in zip(PP,NN)])
 for z in S:
  i,j=vd[z];flag=BS[z];forbid=flag
  for k in range(ff):
   if PP[k]&flag:forbid|=PP[k]
   if NN[k]&flag:forbid|=NN[k]
  for k in range(ff):
   pi,nj=PP[k],NN[k];ti=tips[k]
   if nj&flag:
    req=2-int(ti[i]>0)-int(ti[j]>0)
    if (pi&~forbid).bit_count()<req:return False
   if pi&flag:
    req=6-int(ti[i]<0)-int(ti[j]<0)
    if (nj&~forbid).bit_count()<req:return False
 return True

def lifts2(cs):
 from collections import deque
 gg=genperms(cs);v=np.array([c[-1]for c in cs]);r=np.array([D[14]+D[c[0]]-c[-1]for c in cs]);A=np.zeros((len(cs),len(cs)),bool)
 aa=anchor(cs);seen=set(aa);q=deque(aa);re=records(cs)
 for i in aa:
  nn=pairs0(cs[i],cs,v,r);A[i,[j for j in nn if weak([re[i],re[j]])]]=True
 while q:
  a=q.popleft()
  for g in gg:
   j=int(g[a])
   if j in seen:continue
   seen.add(j);q.append(j);A[j]=A[a][g]
 assert len(seen)==len(cs) and np.all(A==A.T)
 return A
M10=list(mat(list(range(10))));ALL=(1<<945)-1
MP={(a,b):sum(1<<j for j,m in enumerate(M10)if (a,b) in m)for a,b in C(range(10),2)}
def rangeJ(H,cs,ids,W):
 L=[e for e in H if not {0,2}.intersection(vd[e])];R={e:i for i,e in enumerate(L)};J0=ALL
 for i,j in C(range(10),2):
  if set(vd[L[i]])&set(vd[L[j]]):J0&=~MP[i,j]
 LA=[]
 for u in ids:
  f=cs[u][-1];neg=[i for i,e in enumerate(L)if f[e]<0]
  assert len(neg)==4
  j0=J0
  for a,b in C(neg,2):j0&=~MP[a,b]
  a=b=hit=0
  for e in H:
   if e in R:
    i=R[e]
    if i in neg:continue
    hitj=0
    for j in neg:hitj|=MP[tuple(sorted((i,j)))]
   else:hitj=ALL
   jya=hitj if (W[0][e]>>u)&1 else 0;jyb=hitj if (W[1][e]>>u)&1 else 0
   hit|=a&jyb|b&jya;a|=jya;b|=jyb
  LA.append(j0&hit)
 return LA,J0
def highK(H,cs,maps,A,W,K=7):
 ids=list(bits(testH(H,maps)&witness(H,W)));n=len(ids)
 if n<K:return
 LA,J0=rangeJ(H,cs,ids,W);nb=[int.from_bytes(z.tobytes(),'little')for z in np.packbits(A[np.ix_(ids,ids)],axis=1,bitorder='little')]
 def rec(U,S,u):
  while U and len(u)+U.bit_count()>=K:
   k=U&-U;U-=k;i=k.bit_length()-1;jjs=S&LA[i]
   if not jjs:continue
   v=(*u,ids[i])
   if len(v)==K:yield v,jjs;continue
   yield from rec(U&nb[i],jjs,v)
 yield from rec(sum(1<<i for i,j in enumerate(LA)if j),J0,())

def couple(f,sites,Pr,U,A):
 v=f[sites];vs=f[Pr][:,None];P=(v>0).astype(np.int8);N=(v<0).astype(np.int8)
 yP=U@P;yN=U@N;sP=A@P;sN=A@N
 M=~(((vs<0)&((yN>0)|(yP>2)))|((vs>0)&(yP>0))|((vs==0)&(yP>2)))
 # every neutral b seeing two positives, all its nonnegative neighbors see no positive.
 yn=(U@((v==0)&(sP>0)).astype(np.int8))>0
 sn=(U@((v==0)&(sP==2)).astype(np.int8))>0
 M&=~((vs==0)&(((yP==2)&yn)|((yP>0)&sn)))
 # no other positive when S vertex already sees full P budget
 done=((v<0)&(sP==2))|((v==0)&(sP==2))|(v>0)
 M&=~((vs>0)&((U@done.astype(np.int8))>0))
 return M
def cmat(c,board):
 sites,Pr,xx,U,E,A=board
 v=c[-1];r=D[14]+D[c[0]]-v;m=couple(v,sites,Pr,U,A)&couple(r,sites,Pr,U,A)&E
 # original two other darks: one of two opposite MM at x and one actual exceptional neutral W
 wy,wm=c[2],c[3];MM={F(a,b)for a,b in wm};mseen={s for s in sites if s in MM};assert len(mseen)==2
 for idx,(a,b)in enumerate(wy[1:],1):
  y=F(a,b);i=Pr.index(y)
  for j,xxp in enumerate(xx):
   if not m[i,j]:continue
   if len(mseen&set(xxp))!=1:m[i,j]=False;continue
   w=next(k for k in xxp if k not in mseen)
   if w<14 or w not in rdW(c,idx):m[i,j]=False
 # reflected dual neutral witness for two seen MM has parents negative for refl
 for j,e in enumerate(xx):
  if set(e)!=mseen:continue
  for i,z in enumerate(Pr):
   if any(r[k]>=0 for k in vd[z]) or r[z]!=0 or v[z]!=0:m[i,j]=False
 return m
def rdW(c,k):
 p,yt,yp,mm,v=c;lab={t:u for u,z in enumerate(yp)for t in z}
 return {F(p^1,a)for a in yt}|{F(a,b)for a,b in C(yt,2)if lab[a]!=lab[b]and 3-k in (lab[a],lab[b])}


def makeS(H,J):
 sites=[*V,*H,lead,X];po={v:i for i,v in enumerate(sites)};A=np.zeros((28,28),int)
 for t in V:A[t,t^1]=A[t,26]=A[26,t]=1
 for y in [X,*H]:
  for t in vd[y]:A[t,po[y]]=A[po[y],t]=1
 for a,b in J:A[po[a],po[b]]=A[po[b],po[a]]=1
 for a in H:A[po[X],po[a]]=A[po[a],po[X]]=1
 xt=[0,2,*H];Pr=[n for n in vd if n not in {X,*H}]
 pp=[set(vd[n])for n in Pr];xx=[]
 for a,b in C(xt,2):
  if A[po[a],po[b]]:continue
  ids=tuple(x for x in sites if x not in xt and x!=X and A[po[x],po[a]] and A[po[x],po[b]])
  if ids:assert len(ids)==1;continue
  xx.append((a,b))
 assert len(xx)==len(pp)==71
 # signature neighbor S: (rowP, colX, sites)
 U=np.zeros((71,71,28),np.int8)
 for i,y in enumerate(pp):
  for t in y:U[i,:,po[t]]=1
 for j,x in enumerate(xx):
  for t in x:U[:,j,po[t]]=1
 E=np.ones((71,71),bool)
 for t in (0,2):E&=np.array([t in R for R in pp])[:,None]==np.array([t in R for R in xx])[None,:]
 cap=2-A-A@A;np.fill_diagonal(cap,14-np.diag(A@A));assert cap.min()>=0
 for i,j in C(range(28),2):
  if cap[i,j]==0:E&=~(U[:,:,i].astype(bool)&U[:,:,j].astype(bool))
 return sites,Pr,xx,U,E,A

def verify(lo=0,hi=161):
 cs=gen();maps=bmap(cs);W=mkw(cs);A=lifts2(cs);ct=Counter()
 assert len(cs)==7200 and anchor(cs)==[0,1,3,4]
 for kk,S in enumerate(gshape()):
  if not lo<=kk<hi:continue
  ct['topologies']+=1
  for H in board(S):
   ct['boards']+=1;Jbb={};JJm={};flag=False
   for K,js in highK(H,cs,maps,A,W,7):
    ct['septuples']+=1
    if not flag:ct['high_boards']+=1;flag=True
    L=[e for e in H if not {0,2}.intersection(vd[e])]
    for j in bits(js):
     ct['refinements']+=1
     if j not in Jbb:
      JJ=tuple((L[a],L[b])for a,b in M10[j]);Jbb[j]=makeS(H,JJ);JJm[j]={}
     bb=Jbb[j];m=JJm[j]
     for i in K:
      if i not in m:m[i]=cmat(cs[i],bb)
     z=np.logical_and.reduce([m[i]for i in K])
     if not z.any(1).all():ct['empty_row']+=1;continue
     if not z.any(0).all():ct['empty_column']+=1;continue
     raise AssertionError((kk,H,j,K,'unexcluded'))
 print('exact',lo,hi,dict(sorted(ct.items())),flush=True)
 if (lo,hi)==(0,161):
  assert [ct[k]for k in ('topologies','boards','high_boards','septuples','refinements')]==[161,57019,126,2139,15400]
  assert ct['empty_row']+ct['empty_column']==15400
  print('PASS: same-role occupancy at most six on the +230 face',flush=True)
if __name__=='__main__':
 import sys
 verify(*map(int,sys.argv[1:]))
