#!/usr/bin/env python3
"""Exact replay. Python 3.10+, NumPy (integer arrays only); no solver required."""
import sys,itertools,base64,zlib,json
from pathlib import Path
CHUNKS=12
from collections import Counter
from itertools import combinations,permutations,product
from functools import lru_cache
import numpy as np
from itertools import combinations,product
def proj2choices():
 # Two prisms: S1--F2 and S2--F1 by matching same index.
 # Signs order S1,S2,F1,F2. Each doublecap u sees all four sites of label u.
 # Positive h-shoulder site records neighbors in two F; one copy on diagonal, two off.
 W=[(r,c,n)for r,c in product(range(3),repeat=2)for n in range(1+(r!=c))];out={}
 for a,b,c,d in product(range(3),repeat=4):
  if a==d or b==c:continue
  for z in [-1]+[j for j in range(3)if j not in (a,b,c,d)]:
   def row(i,j,x,y):
    cand=[k for k,(r,s,_)in enumerate(W)if r!=i and s!=j]
    dem=[[3*(u!=i)-int(u==x)-int(u==z) for u in range(3)],[3*(u!=j)-int(u==y)-int(u==z)for u in range(3)]]
    return [frozenset(S)for S in combinations(cand,5-(z>=0))if all([sum(W[k][n]==u for k in S)for u in range(3)]==dem[n]for n in range(2))]
   P=row(c,d,b,a);Q=row(a,b,d,c)
   for p,q in product(P,Q):
    # Signature signed residual P,Q and common positive (root group slots are fixed)
    full=frozenset(list(p)+[15+k for k in q]+[30+a,33+b,36+c,39+d]+([]if z<0 else[42+z]))
    out.setdefault((a,b,c,d),[]).append((z,p,q,full))
 return W,out

def core2(piv,pr):
 a,b,c,d=piv;z,pp,qq,full=pr
 # core S1,S2,F1,F2
 A=np.zeros((12,12),dtype=int)
 for g in range(4):
  for j in range(3):
   for k in range(j):A[3*g+j,3*g+k]=A[3*g+k,3*g+j]=1
 for g,h in [(0,3),(1,2)]:
  for j in range(3):A[3*g+j,3*h+j]=A[3*h+j,3*g+j]=1
 ix=(a,b,c,d);y=np.array([int(j==ix[g])-int(g>=2)for g in range(4)for j in range(3)])
 h=np.array([(-1)**(g//2)for g in range(4)for j in range(3)]);q=y-h
 bins=Counter()
 def add(roots,f,g,n=1):bins[tuple(roots),f,g]+=n
 for u in range(3):add([u,3+u,6+u,9+u],int(u==z),int(u==z))
 # each antipodal group S_i-F_i has 2 common zeros in each cross vertex pair; subtract their shared cap
 for g in range(2):
  for j,k in product(range(3),repeat=2):add([3*g+j,3*(g+2)+k],0,0,2-int(j==k))
 for t,(j,k,_)in enumerate(w2):
  add([6+j,9+k],int(t in pp),int(t in pp)-1);add([j,3+k],int(t in qq)-1,int(t in qq))
 k=4-(z>=0)
 add([],-1,-1,k);add([],0,0,24-k)
 t=list(bins);nn=np.array([bins[x]for x in t],dtype=int);f=np.array([x[1]for x in t]);g=np.array([x[2]for x in t])
 B=np.array([[int(j in x[0])for j in range(12)]for x in t],dtype=int)
 assert nn.sum()==87 and np.all(A@A+B.T@(nn[:,None]*B)==12*np.eye(12,dtype=int)-A+2)
 return A,y,q,B,f,g,nn

def boards2pair(p,v,w,kcap):
 # known corners; each bin compresses outer sites with same root adjacency and both 125-pair signs
 aa,yy,qq,b0,f0,g0,nn0=core2(p,v);z1,pp,qp,_=v;z2,pp2,qp2,_=w
 bins=Counter()
 def ad(m,x,n=1):
  if n:bins[m,tuple(x)]+=n
 for j in range(3):
  ad(sum(1<<(3*g+j)for g in range(4)),(int(j==z1),int(j==z1),int(j==z2),int(j==z2)))
 for i in range(2):
  for j,k in product(range(3),repeat=2):ad((1<<(3*i+j))|(1<<(3*(i+2)+k)),(0,)*4,2-int(j==k))
 for j,(u,k,_)in enumerate(w2):
  s1=int(j in pp);s2=int(j in pp2);ad((1<<(6+u))|(1<<(9+k)),(s1,s1-1,s2,s2-1))
  s1=int(j in qp);s2=int(j in qp2);ad((1<<u)|(1<<(3+k)),(s1-1,s1,s2-1,s2))
 k1=4-(z1>=0);k2=4-(z2>=0)
 ad(0,(-1,)*4,kcap);ad(0,(-1,-1,0,0),k1-kcap);ad(0,(0,0,-1,-1),k2-kcap);ad(0,(0,)*4,24-k1-k2+kcap)
 return aa,np.c_[yy,qq,yy,qq],bins
def canonpair2(p,v,w,kcap):
 aa,y,bins=boards2pair(p,v,w,kcap);cand=[]
 for flip,ex,swa in product(range(2),repeat=3):
  # canonical physical corner pivot sequence under relabellings; only kept label permutations matching lex minim pivot seq in each orbit
  for pm in permutations(range(3)):
   perm=tuple(3*((h//2^flip)*2+(h%2^ex))+pm[j]for h in range(4)for j in range(3))
   piv=tuple(sorted(perm[3*i+p[i]]for i in range(4)))
   if piv!=minpiv2[p]:continue
   def re(m):return sum(1<<perm[i]for i in range(12)if m>>i&1)
   cand.append((piv,tuple(sorted((re(m),tuple(q[(j^(flip+2*swa))]for j in range(4)),n)for (m,q),n in bins.items()))))
 return min(cand)

def bits2root():
 # map 30 residual sites + 12 roots + 3 caps to their known root-neighborhood mask
 A=core2(next(iter(pt2)),next(iter(pt2.values()))[0])[0]
 ds=[(1<<(6+r))|(1<<(9+s))for r,s,_ in w2]+[(1<<r)|(1<<(3+s))for r,s,_ in w2]+[sum((int(z)<<j)for j,z in enumerate(v))for v in A]+[sum(1<<(3*g+j)for g in range(4))for j in range(3)]
 return ds
def heights2(v):
 z,pp,qq,ss=v
 # signed difference between two candidate Y's represented by selection indicators, with common unsigned base h- negative and dark residual K
 return [sum(nr2[u]>>j&1 for u in ss)for j in range(12)]
def deltaok2(vv,vvv,s,flags=(False,False)):
 # s is HALF squared norm (signed-unit). All 12 roots' indicated delta degrees exact
 no018,no026=flags
 if s<7 or s==9 and no018 or s==13 and no026:return False
 if s>8:return True
 aa,bb=vv[-1],vvv[-1];P=aa-bb;M=bb-aa
 for j in range(12):
  r=30+j;xp=sum(nr2[v]>>j&1 for v in P);xm=sum(nr2[v]>>j&1 for v in M)
  if r in P and (xp!=0 or xm!=4):return False
  if r in M and (xm!=0 or xp!=4):return False
  if r not in M|P and (xp!=xm or xp>s-6):return False
 return True

baseok2=deltaok2
def improveddeck2(v,w,s,flags):
 if not baseok2(v,w,s,flags):return False
 if s>8:return True
 A,B=v[-1],w[-1];X=A-B;Y=B-A;rx=sum(1<<(x-30)for x in X if 30<=x<42);ry=sum(1<<(y-30)for y in Y if 30<=y<42);out=((1<<12)-1)&~(rx|ry)
 for T in (X,Y):
  for i in T:
   co=[(nr2[i]&nr2[j]&out).bit_count()for j in T if i!=j]
   if max(co+[0])>s-7 or sum(co)>2*(s-7):return False
 for x in X:
  for y in Y:
   if (nr2[x]&nr2[y]&out).bit_count()>2:return False
 return True

def contactdeck2(v,w,s,flags):
 if not improveddeck2(v,w,s,flags):return False
 if s>8:return True
 X=v[-1]-w[-1];Y=w[-1]-v[-1];rx=sum(1<<(x-30)for x in X if 30<=x<42);ry=sum(1<<(x-30)for x in Y if 30<=x<42);out=4095&~(rx|ry)
 d=[sum(nr2[i]>>j&1 for i in X)for j in range(12)]
 adj=nr2[30:42]
 for i in range(12):
  if not out>>i&1:continue
  u,v2=[sum(1 for j in range(12)if out&adj[i]&(1<<j) and d[j]==lv)for lv in (0,2)]
  if s==7 and d[i]==0 and u:return False
  if s==8:
   # Extend known ZERO roles to 14-2*d degree with at most 11 blind and 8 doubles global
   diff=2-3*d[i];np2=max(v2,u+diff);np0=np2-diff
   if np2>8 or np0>11 or np2+np0>14-2*d[i]:return False
 return True

def checkcapdp(item,ind):
 p,v,w,ki,num=item;A,y,bins=boards2pair(p,v,w,ki);rows=list(bins);bn=[bins[t]for t in rows];bm=[t[0]for t in rows];ff=[t[1]for t in rows]
 # input: the zero-cap board observed in the numerical search; not a fitted parameter
 u=ind;B0=np.array([(bm[u]>>j)&1 for j in range(12)],dtype=int);rem=14-sum(B0);need=(2-B0-B0@A).tolist();Y=(-4*np.array(ff[u])-2-B0@y).tolist();D=np.array([z[0]-z[2]for z in ff]);du=D[u]
 droot=[sum(n for n,z,m in zip(bn,D,bm)if z==1 and m>>j&1)for j in range(12)]
 if du:ud=(4*int(du<0),4*int(du>0))
 elif any(B0[j] and droot[j]==0 for j in range(12)):ud=(1,1)
 else:ud=None
 ca=[]
 for j in range(len(rows)):
  if (bm[j]&bm[u]).bit_count()>1 or du and D[j]==du:continue
  if any((bm[j]>>k&1)and need[k]==0 for k in range(12)):continue
  ub=int(bn[j])-(j==u)
  if ub:ca.append((int(bm[j]),tuple(ff[j]),int(D[j]),int(ub),j))
 ca.sort(key=lambda t:-t[0].bit_count())
 yes=0;nodes=0;end=0
 def rec(i,r,nleft,fleft,pos,md,oldps,oldms):
  nonlocal yes,nodes,end;nodes+=1
  if r<0 or any(v<0 for v in nleft)or any(abs(v)>r for v in fleft):return
  if ud is None and (pos>1 or md>1):return
  if ud is not None and (pos>ud[0]or md>ud[1]):return
  if not r:
   end+=1
   if not any(nleft)and not any(fleft)and ((ud is None and pos==md<=1) or (pos,md)==ud):
    for z in range(4):
     if ff[u][z]==1 and oldps[z]>1 or ff[u][z]==-1 and oldms[z]>2:return
    yes+=1
   return
  if i==len(ca):return
  b,F,d,ub,_=ca[i];nc=int(min([r,ub]+[nleft[j]for j in range(12)if b>>j&1]));ix=[j for j in range(12)if b>>j&1]
  for k in range(nc+1):
   nl=nleft[:]
   for j in ix:nl[j]-=k
   rec(i+1,r-k,nl,[v-k*x for v,x in zip(fleft,F)],pos+k*(d>0),md+k*(d<0),[v+k*(x>0)for v,x in zip(oldps,F)],[v+k*(x<0)for v,x in zip(oldms,F)])
 rec(0,rem,need,Y,0,0,(B0@(y>0).astype(int)).tolist(),(B0@(y<0).astype(int)).tolist())
 return len(ca),nodes,end,yes

from itertools import permutations
r016=(53,77,83,106,154,166,169,212)
r014=tuple(sum(((i&j).bit_count()%2)<<(j-1)for j in range(1,8))for i in range(1,8))
@lru_cache(None)
def dautos(de):
 out=[];n=len(de);co=tuple(sum((de[i]>>j&1)<<i for i in range(n))for j in range(n))
 for pm in permutations(range(n)):
  ccc=[sum(((c>>pm[j])&1)<<j for j in range(n))for c in co]
  if set(ccc)==set(co):out.append(pm)
 return out
def embed2d(item,lim=3,numeric=False):
 p,v,w,ki,s=item;A,y,bins=boards2pair(p,v,w,ki);de=r014 if s==7 else r016;rlist=[q for q,n in bins.items()for _ in range(n)if q[1][0]>q[1][2]];clist=[q for q,n in bins.items()for _ in range(n)if q[1][0]<q[1][2]];index=lambda lst,el:sorted(set(lst)).index(el)
 assert len(rlist)==len(clist)==s
 def rb(aa):return sum((int(v)<<i)for i,v in enumerate(aa))
 coreA=[rb(row)for row in A];co=tuple(sum((de[i]>>j&1)<<i for i in range(s))for j in range(s))
 def options(items,rows,sym):
  ass=[];se=set();sis=list(sorted(set(items)))
  ids=tuple(sis.index(x)for x in items);M=tuple(x[0]for x in sis);D=[[((m&n).bit_count())for n in M]for m in M];N=[[2-(a&b).bit_count()for b in rows]for a in rows]
  for pm in permutations(ids):
   if pm in se:continue
   if sym:
    for aa in sym:se.add(tuple(pm[j]for j in aa))
   else:se.add(pm)
   if any(D[pm[i]][pm[j]]>N[i][j]for i,j in combinations(range(s),2)):continue
   ass.append(tuple(sis[k]for k in pm))
  return ass
 l=options(rlist,de,dautos(de));r=options(clist,co,[]);good=[]
 def pattern(vv):return np.array([[int(m>>j&1)for j in range(12)]for m,ys in vv]); 
 if not l or not r:return len(l),len(r),0,[]
 DB=np.array([[t>>k&1 for k in range(s)]for t in de]);rrB=np.stack([pattern(o)for o in r]);rrF=np.array([[a[1]for a in o]for o in r]);rm=np.array([[a[0]for a in o]for o in r]);crossne=DB@rrB;rmCore=rrB@A;maxN=2-DB
 for pp in l:
  LB=pattern(pp);LF=np.array([a[1]for a in pp]);LBcore=LB@A;LBnr=DB.T@LB
  ok=(((rrB@LB.T).transpose(0,2,1)<=maxN).all(axis=(1,2)))&((crossne+LBcore<=2-LB).all(axis=(1,2)))&((rmCore+LBnr<=2-rrB).all(axis=(1,2)))
  jjj=np.where(ok)[0]
  if jjj.size:
   # check induced known positive/negative space
   pp0=LB@(y>0).astype(int);pn0=LB@(y<0).astype(int);cc0=rrB[jjj]@(y>0).astype(int);cn0=rrB[jjj]@(y<0).astype(int)
   f=rrF[jjj];lp=pp0+DB@(f>0);lc=pn0+DB@(f<0);rp=cc0+DB.T@(LF>0);rc=cn0+DB.T@(LF<0)
   ok2=((lp<=np.where(LF==1,1,np.where(LF==-1,4,14))).all(axis=(1,2)))&((lc<=np.where(LF==-1,2,14)).all(axis=(1,2)))&((rp<=np.where(f==1,1,np.where(f==-1,4,14))).all(axis=(1,2)))&((rc<=np.where(f==-1,2,14)).all(axis=(1,2)))
   for j in jjj[ok2]:
    good.append((pp,r[j]))
    if lim and len(good)>=lim:return len(l),len(r),len(good),good
 return len(l),len(r),len(good),good

def deckmask16():
 rows=r016;de=[x<<8 for x in rows]+[sum((rows[r]>>j&1)<<r for r in range(8))for j in range(8)]
 pairs=[(i,j)for i,j in combinations(range(8),2)if (de[i]&de[j]).bit_count()==1];mns=[(i,j)for i,j in combinations(range(8,16),2)if (de[i]&de[j]).bit_count()==1]
 mm=[0]+[(1<<i)|(1<<j)for i,j in product(range(8),range(8,16))]
 for v,w in product(pairs,mns):
  mask=sum(1<<i for i in v+w)
  if max((de[i]&mask).bit_count()for i in v+w)<=1:mm.append(mask)
 sig=np.array([[(m>>j)&1 for j in range(16)]for m in mm],dtype=int);DM=np.array([[(m>>j)&1 for j in range(16)]for m in de],dtype=int)
 return mm,sig,DM

def fast016data(it,emb,mode=0):
 A,Y,bins=boards2pair(*it[:4]);p,r=emb;vv=p+r;L=np.array([[(m>>j)&1 for j in range(12)]for m,q in vv],dtype=int);F=np.array([q for m,q in vv],dtype=int);B0=[((m,q),n)for (m,q),n in bins.items()if q[0]==q[2]]
 B=np.array([[(m>>j)&1 for j in range(12)]for (m,q),n in B0],dtype=int);Z=np.array([q for (m,q),n in B0],dtype=int);nn=np.array([n for (m,q),n in B0],dtype=int)
 deg=10-L.sum(axis=1);cr=2-L-L@A-DECK@L;pd=2-DECK-DECK@DECK.T-L@L.T
 gi,gj=np.triu_indices(16,1);yp=-4*F-2-L@Y-DECK@F
 if np.min(cr)<0 or np.min(pd[gi,gj])<0:return 'negative',None
 l0=DMASK@L;em=np.all(l0[None,:,:]+(B+B@A)[:,None,:]<=2,axis=2)
 em&=np.all((DMASK@DECK+DMASK)[None,:,:]+(B@L.T)[:,None,:]<=2,axis=2)
 em&=np.all((DMASK@(F>0).astype(int))[None,:,:]+(B@(Y>0).astype(int))[:,None,:]<=np.where(Z==1,1,np.where(Z==-1,4,14))[:,None,:],axis=2)
 em&=np.all((DMASK@(F<0).astype(int))[None,:,:]+(B@(Y<0).astype(int))[:,None,:]<=np.where(Z==-1,2,14)[:,None,:],axis=2)
 em&=((B@(cr==0).T.astype(int))@DMASK.T==0)
 dcol=DMASK[:,gi]*DMASK[:,gj];em&=(dcol@(pd[gi,gj]==0).astype(int)==0)[None,:]
 if em.sum(axis=1).min()==0:return 'zero bin',None
 e0=em.astype(int);may=(e0@DMASK>0).astype(int);must=((e0@(1-DMASK))==0).astype(int)
 if np.any(nn@may<deg)or np.any(nn@must>deg):return 'degree',None
 if np.any((nn[:,None]*may).T@B<cr)or np.any((nn[:,None]*must).T@B>cr):return 'crhits',None
 may2=(e0@dcol>0).astype(int);must2=(e0@(1-dcol)==0).astype(int)
 if np.any(nn@may2<pd[gi,gj])or np.any(nn@must2>pd[gi,gj]):return 'pdhits',None
 if mode==0:return 'survive',None
 return 'board',(B,Z,nn,deg,cr,pd,yp,em)

def verify_price(raw, vec):
    B,Z,nn,deg,cr,pd,yf,em=raw
    n=len(nn); I,J=np.triu_indices(16,1)
    x=np.asarray(vec,dtype=np.int64)
    assert len(x)==n+16+192+32+120 and max(abs(x))<10**8 and all(x[:n]==0)
    W=x[n:n+16][None,:]+B@x[n+16:n+208].reshape((16,12)).T
    W=W+Z[:,0,None]*x[n+208:n+224][None,:]+Z[:,1,None]*x[n+224:n+240][None,:]
    sums=W@DMASK.T+(DMASK[:,I]*DMASK[:,J])@x[n+240:]
    minv=np.where(em,sums,10**15).min(axis=1)
    assert all(abs(t)<10**12 for t in minv)
    rhs=np.r_[nn,deg,cr.flat,yf[:,0],yf[:,1],pd[I,J]]
    val=int(rhs@x-nn@minv)
    assert val<0, ('no strict separation',val)
    return val
def main(bundled=True):
    global w2,pt2,nr2,minpiv2,dmasks,DMASK,DECK
    w2,pt2=proj2choices();assert len(pt2)==36 and sum(map(len,pt2.values()))==984
    nr2=bits2root(); dmasks,DMASK,DECK=deckmask16()
    assert len(dmasks)==113 and len(dautos(r016))==8
    transpose=tuple(sum(((x>>j)&1)<<i for i,x in enumerate(r016))for j in range(8))
    dual=(0,4,1,5,2,6,7,3)
    assert {sum(((x>>dual[j])&1)<<j for j in range(8))for x in transpose}==set(r016)
    minpiv2={p:min(tuple(sorted(3*((h//2^flip)*2+(h%2^ex))+pm[p[h]]for h in range(4)))for pm in permutations(range(3))for flip,ex in product(range(2),repeat=2))for p in pt2}
    wanted={};rawc=0
    for p,vs in pt2.items():
        if tuple(sorted(3*i+p[i]for i in range(4)))!=minpiv2[p]:continue
        for vi,v in enumerate(vs):
            for w in vs[:vi]:
                a,b=(4-(t[0]>=0)for t in (v,w))
                m=(len(v[-1]^w[-1])+a+b)//2
                for ki in range(min(a,b)+1):
                    s=m-ki
                    if not contactdeck2(v,w,s,(True,False)):continue
                    assert s in (7,8)
                    rawc+=1;can=canonpair2(p,v,w,ki)
                    wanted.setdefault(can,(p,v,w,ki,s))
    assert rawc==800 and Counter([v[-1]for v in wanted.values()])=={7:10,8:5}
    print('PASS 36 rootings, 984 projected receipts; pinned-pair candidates 800 before symmetries, 15 after')
    if bundled:
        raw=b''.join(Path(__file__).resolve().with_name(f'prices-{i}.b64').read_bytes().strip()for i in range(CHUNKS))
        receipt=json.loads(zlib.decompress(base64.b64decode(raw)))
    else:receipt={}
    checked=Counter();ug={}
    for i,item in enumerate(wanted.values()):
        if item[-1]==7:
            # one of the three literal rung cap sites suffices on each board
            checks=[checkcapdp(item,j)for j in range(3)]
            assert any(x[-1]==0 for x in checks)
            checked['014']+=1
            continue
        pp,qq,cnt,emb=embed2d(item,lim=0)
        assert cnt=={7:708,9:172,10:76,11:2400,14:472}[i]
        if not bundled:continue
        rr=receipt[str(i)];idx=rr['uses'];pool=rr['prices'];assert len(idx)==cnt
        worst=-10**15;tagc=Counter()
        for j,e in enumerate(emb):
            ti,raw=fast016data(item,e,1)
            if ti!='board':
                assert idx[j]==-1;tagc[ti]+=1;continue
            assert 0<=idx[j]<len(pool)
            val=verify_price(raw,pool[idx[j]]);worst=max(worst,val);tagc['dual']+=1
        checked['016']+=cnt;ug[i]=worst
        print('PASS 016',i,'row/column full maps',pp,qq,'joint frames',cnt,'strict certificates / immediate failures',dict(tagc),'worst',worst)
    assert checked['014']==10
    if bundled:
        assert checked['016']==3828 and all(t<0 for t in ug.values())
        print('PASS all four-root multiplicities at most one: n_h <= 36 for k_h=2 without true 018')
if __name__=='__main__':
    main()
