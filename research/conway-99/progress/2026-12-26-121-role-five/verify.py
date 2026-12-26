"""Exact fixed-role 121 occupancy on the +230 face. Python standard library."""
from itertools import combinations as C, permutations, product
from collections import Counter,deque
from functools import lru_cache
V=tuple(range(14));p0=98
eds=[(a,b) for a,b in C(V,2) if b!=(a^1)]
fr={ab:j+14 for j,ab in enumerate(eds)};vd={v:k for k,v in fr.items()};X=fr[0,2]
def F(i,j):return fr[tuple(sorted((i,j)))]
def bits(m):
 while m:
  a=m&-m;yield a.bit_length()-1;m-=a
def mask(S):return sum(1<<i for i in S)
def mat(Z):
 if not Z:yield ();return
 for i in range(1,len(Z)):
  for a in mat(Z[1:i]+Z[i+1:]):yield ((Z[0],Z[i]),)+a
M99=(1<<99)-1;M71=(1<<71)-1
def sig(v,a):
 return int(v[0]>>a&1)-int(v[1]>>a&1)
def mkcs():
 C0=[]
 for p in range(4,14):
  ax=[i for i in range(2,7) if i!=p//2]
  for sc in product((0,1),repeat=4):
   yy=(0,2)+tuple(2*i+s for i,s in zip(ax,sc));zz=tuple(t^1 for t in yy)
   for yp0 in mat(yy[2:]):
    yp=((0,2),)+yp0
    for zm in mat(zz):
     f=(mask((p0,p,*[F(*ab)for ab in yp])),mask((p^1,*yy,*[F(p,t)for t in zz],*[F(*ab)for ab in zm])))
     r=(mask((p0,p,*[F(*ab)for ab in zm])),mask((p^1,*zz,*[F(p,t)for t in yy],*[F(*ab)for ab in yp])))
     C0.append((p,yy,yp,zm,f,r))
 return C0
nt=[mask((p0,i^1,*[z for z,e in vd.items()if i in e]))for i in V]+[mask(V)]
def high_base(q,n,unit):
 if q==0:return (n==0 or n>=14) and not(n<=24 and not unit)and not(n in (18,26)and unit)
 if q==1:return n>=21 and not(n==25 and unit)and not(n==21 and not unit)
 if q==2:return n>=22 and n not in (24,28)
 return n>=11*q
def onepair(v,w):
 for sg0 in (1,-1):
  q=1+sg0;pp,nn=w if sg0==1 else w[::-1];u,z=v
  ps2=u&pp;ns2=z&nn;doub=ps2|ns2;pos=ps2|(u&~(pp|nn))|(pp&~(u|z));neg=ns2|(z&~(pp|nn))|(nn&~(u|z))
  norm=pos.bit_count()+neg.bit_count()+3*doub.bit_count()
  if not high_base(q,norm,not doub) or (not q and norm in (0,14,16)):return False
  for ii,neighbors in enumerate(nt):
   t=ii if ii<14 else p0;bit=1<<t;vt=((pos&bit)!=0)-((neg&bit)!=0)+((ps2&bit)!=0)-((ns2&bit)!=0)
   for sg in (-1,1):
    rr=abs(q+sg);ss=norm+23+2*sg*(7*vt+2*q)
    # Unit needed only for charge-one 21/25. Station outside its own tip has values -1 or 0.
    unit=vt==-2*sg and not (doub&~(neighbors|bit)) and not(neighbors&(neg if sg>0 else pos))
    if not high_base(rr,ss,unit):return False
 return True
def weak4(fields):
 ff=[]
 for v in fields:
  P,N=v;ff.append((P&((1<<98)-(1<<14)),N&((1<<98)-(1<<14)),P,N))
 for z in set(a for P,N,_,_ in ff for a in bits(P|N)):
  b=1<<z;block=b
  for P,N,_,_ in ff:
   if P&b:block|=P
   if N&b:block|=N
  tips=mask(vd[z])
  for P,N,p,n in ff:
   if N&b and (P&~block).bit_count()<2-(p&tips).bit_count():return False
   if P&b and (N&~block).bit_count()<6-(n&tips).bit_count():return False
 return True
def syms(cs):
 sw=[[2,3,0,1]+list(range(4,14))]
 for i in range(4,14,2):
  w=list(V);w[i],w[i+1]=w[i+1],w[i];sw.append(w)
 for i in range(4,12,2):
  w=list(V);w[i:i+4]=[i+2,i+3,i,i+1];sw.append(w)
 lk={c[4]:i for i,c in enumerate(cs)};perm=[]
 for w in sw:
  v=w+[F(w[i],w[j])for i,j in eds]+[p0];one=[1<<t for t in v]
  def permask(m):return sum(one[t]for t in bits(m))
  perm.append([lk[permask(c[4][0]),permask(c[4][1])]for c in cs])
 return perm
def makeco(cs):
 gg=syms(cs);n=len(cs);A=[None]*n
 for i in (0,1,3,4):
  assert A[i] is None
  p,*_,f,r=cs[i];ok=bytearray(n)
  for j,c in enumerate(cs):
   a,*_,u,v=c
   if a!=p and len(set(cs[i][2])&set(c[2]))<=2 and (a!=(p^1) or abs(((f[0]&u[0]).bit_count()+(f[1]&u[1]).bit_count()-(f[0]&u[1]).bit_count()-(f[1]&u[0]).bit_count())-2)<=5) and all(onepair(x,y)for x in (f,r)for y in (u,v)) and weak4((f,r,u,v)):ok[j]=1
  A[i]=bytes(ok);q=deque([i])
  while q:
   a=q.popleft();row=A[a]
   for perm in gg:
    b=perm[a]
    if A[b] is None:
     A[b]=bytes(map(row.__getitem__,perm));q.append(b)
 assert all(k is not None for k in A)
 return A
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
def pre(cs):
 F0=dict.fromkeys(vd,0);MN=dict.fromkeys(vd,0);WM=dict.fromkeys(vd,0);W=[dict.fromkeys(vd,0) for _ in range(2)]
 for i,(p,Y,yp,mm,f,r)in enumerate(cs):
  b=1<<i
  for t in Y:F0[F(p,t)]|=b;WM[F(p,t^1)]|=b
  for a,c in yp:F0[F(a,c)]|=b
  for a,c in mm:MN[F(a,c)]|=b
  for e,ome in enumerate((1,2)):
   for z in rdW(cs[i],ome):W[e][z]|=b
 return (F0,MN,WM),W
def rdW(c,k):
 p,Y,yp,mm,f,r=c;lab={t:u for u,z in enumerate(yp)for t in z}
 return {F(p^1,t)for t in Y}|{F(a,b)for a,b in C(Y,2)if lab[a]!=lab[b]and 3-k in (lab[a],lab[b])}
def testH(H,maps):
 F0,MN,_=maps;a=b=d=bd=0
 for y in H:
  bd|=F0[y];t=MN[y];d|=a&b&t;b^=a&t;a^=t
 return b&~a&~d&~bd
def witness(H,W,allowed=None):
 N=0;A=B=S=0
 for i,e in enumerate(H):
  x,y=W[0][e],W[1][e]
  if allowed is not None:
   t=allowed[i];x&=t;y&=t
  S|=(A&y)|(B&x);A|=x;B|=y
 return S
M10=list(mat(list(range(10))));ALL=(1<<945)-1
MP={(a,b):sum(1<<j for j,m in enumerate(M10)if (a,b) in m)for a,b in C(range(10),2)}
def rangeJ(H,cs,ids,W):
 L=[e for e in H if not {0,2}.intersection(vd[e])];R={e:i for i,e in enumerate(L)};J0=ALL
 for i,j in C(range(10),2):
  if set(vd[L[i]])&set(vd[L[j]]):J0&=~MP[i,j]
 LA=[]
 for u in ids:
  f=cs[u][4];neg=[i for i,e in enumerate(L)if (f[1]>>e)&1]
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
 LA,J0=rangeJ(H,cs,ids,W);nb=[sum(1<<j for j,v in enumerate(ids) if A[u][v])for u in ids]
 def rec(U,S,u):
  while U and len(u)+U.bit_count()>=K:
   k=U&-U;U-=k;i=k.bit_length()-1;jjs=S&LA[i]
   if not jjs:continue
   v=(*u,ids[i])
   if len(v)==K:yield v,jjs;continue
   yield from rec(U&nb[i],jjs,v)
 yield from rec(sum(1<<i for i,j in enumerate(LA)if j),J0,())

if __name__=='__main__':
 import sys,json,subprocess
 from pathlib import Path
 lo,hi=(0,161) if len(sys.argv)==1 else tuple(map(int,sys.argv[1:]))
 cs=mkcs();maps,W=pre(cs);A=makeco(cs);stats=Counter()
 js=Path(__file__).with_name('station.js')
 proc=subprocess.Popen(['node',str(js)],stdin=subprocess.PIPE,text=True)
 def send(obj):print(json.dumps(obj,separators=(',',':')),file=proc.stdin)
 send(['init',[[p,Y,yp,mm]for p,Y,yp,mm,f,r in cs],M10])
 for k,S in enumerate(gshape()):
  if not lo<=k<hi:continue
  stats['topologies']+=1
  for H in board(S):
   stats['boards']+=1
   a=[[z,list(bits(Js))]for z,Js in highK(H,cs,maps,A,W,6)]
   if a:
    stats['high_boards']+=1;stats['sextuples']+=len(a)
    stats['refinements']+=sum(len(j)for z,j in a);send(['H',k,H,a])
  if (k-lo)%10==0 or k==hi-1:send(['log',k]);proc.stdin.flush()
 send(['end',lo,hi]);proc.stdin.close();assert proc.wait()==0
 if (lo,hi)==(0,161):
  assert [stats[k]for k in ('topologies','boards','high_boards','sextuples','refinements')]==[161,57019,4143,322452,4800568]
 print('coverage',dict(stats),flush=True)
