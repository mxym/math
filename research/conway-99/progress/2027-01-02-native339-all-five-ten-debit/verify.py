"""Complete six-unknown neighborhoods. Regenerates all inputs from the published 778-board packet.
From this directory: OPENBLAS_NUM_THREADS=1 python3 -IB verify.py [--fork PATH]
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from six import *
def extern(K,L,ex,M,V,p):
 m=(p+3)%6;rp=2-K[:,p]+K@((R-(D24-K)[:,p]+(D24-K)[:,m]==1).astype(np.int16)-K[:,p]);rp[p]+=12
 U=R-(D24-K)[:,p]+(D24-K)[:,m];Ue= np.array([C(int(t)&63)[0]+(int(t)&21).bit_count()+int(t>>p&1)-int(t>>m&1)for t in M],np.int16)
 r=M&63;gok=np.isin(r,[1<<p,1<<m,(1<<p)|(1<<m)]+[(1<<i)|(1<<((i+j)%6))for i in [p,m]for j in [1,-1]])
 ix=np.flatnonzero(gok);B=np.column_stack([np.repeat(V[ix],64,axis=0),np.tile(bits6,(len(ix),1))]);ids=np.repeat(ix,64);F=ex[ids];cap=K@K+K;ok=(B@R==0)&(B@K+B<=2).all(1)
 full=cap[Pa,Pb]==2;ok&=~(B[:,Pa[full]]*B[:,Pb[full]]).any(1)
 ok&=((L==1).sum(0)+(L==-2).sum(0)+(F==1)+(F==-2)<=3).all(1)
 for z in np.flatnonzero((L==-2).any(0)):
  i=np.flatnonzero(L[:,z]==-2)[0];ok&=(F[:,z]!=-2)&((F[:,z]!=1)|(B[:,i]==1))&((F[:,z]>=0)|(B[:,i]==0))
 for z in np.flatnonzero((F==-2).any(0)):
  ok&=(F[:,z]!=-2)|((B[:,L[:,z]==1].sum(1)==(L[:,z]==1).sum())&(B[:,L[:,z]<0].sum(1)==0))
 # ten real 236s. use four here; all parent values on every column are literal.
 for rt in ((p-1)%6,(p+1)%6,(m-1)%6,(m+1)%6):
  if rt==0:continue
  x,y=6+2*rt,7+2*rt
  Z=(D24-K)[:,x]+(D24-K)[:,y]-U[x]*U;Ze=-V[:,x]-V[:,y]-U[x]*Ue
  if abs(Z).max()>1:return
  pp=Z==1;dd=K@pp.astype(np.int16)
  if (dd[pp]>1).any():return
  ok&=(abs(Ze[ids])<=1)&((Ze[ids]!=1)|((B[:,pp].sum(1)<=1)&(B[:,pp&(dd==1)].sum(1)==0)))
 B,F,ids=B[ok],F[ok],ids[ok];o=np.flatnonzero(r[ids]==(1<<p|1<<m));b=B[o];f=F[o]
 a,j=np.where(np.triu(b@b.T==2,k=0));ok=((L==1).sum(0)+(L==-2).sum(0)+(f[a]==1)+(f[a]==-2)+(f[j]==1)+(f[j]==-2)<=3).all(1)
 ok&=((L==-2).sum(0)+(f[a]==-2)+(f[j]==-2)<=1).all(1)
 k1,k2=Pa[cap[Pa,Pb]==1],Pb[cap[Pa,Pb]==1];h=b[a]+b[j]
 ok&=~((h[:,k1]==2)&(h[:,k2]==2)).any(1)
 if not len(a):return
 for h in np.unique(h[ok],axis=0):
  dp=rp-h; es=[]
  for s,i in [(1,p),(-1,m)]:
   who=np.flatnonzero(U==s);zz=np.flatnonzero((K[i]==1)&(U==0))
   free=int(K[np.ix_(zz,zz)].sum()//2+h[zz].sum())-1
   es.append(int((dp if s==1 else dp+4*U)[who].sum()-K[np.ix_(who,who)].sum()//2+free)if free>=0 else -1)
  if es[0]!=es[1]or es[0]not in (4,5):continue
  yield B,ids,h,es[0],U,Ue
def pack(v):return sum(int(x)<<(3*i)for i,x in enumerate(v))
decs={};ns=collections.Counter()
def side(K,p,s,dat,M):
 m=(p+3)%6;r=p if s==1 else m;other=(r+3)%6
 B,ids,h,e,U,Ue=dat
 target=2+12*(np.arange(24)==r)-K[r]-K[r]@K-h
 assert target.min()>=0 and target[r]==6
 B=B[(B<=target).all(1)];code=(B.astype(np.int64)@(2**np.arange(24,dtype=np.int64))).tolist()
 maskK=[sum(int(z)<<i for i,z in enumerate(row))for row in K]
 loc=collections.defaultdict(list)
 for q in code:
  if (q&63) in (1<<r,(1<<r)|(1<<((r-1)%6)),(1<<r)|(1<<((r+1)%6))):loc[q&63].append(q)
 single=sorted(loc[1<<r]);capsA=loc[1<<r|1<<((r-1)%6)];capsB=loc[1<<r|1<<((r+1)%6)]
 def fpack(q):
  if q not in decs:decs[q]=sum(1<<(3*i)for i in range(24)if q>>i&1)
  return decs[q]
 pp=collections.defaultdict(list)
 for a,b in cwr(single,2):
  if (a&b).bit_count()>2:continue
  pp[fpack(a)+fpack(b)].append((a,b))
 root=pack(target);classes=0;best=99;grid=collections.Counter()
 who=[int(i)for i in np.flatnonzero(U==s)];named=sum(1<<i for i in who)
 hull=int(K[np.ix_(who,who)].sum()//2)
 roots=[t for t in ((other-1)%6,(other+1)%6) if t]
 # root r sees free signs s, the source E should be of sign -s.
 assert all(U[6+2*t]==-s for t in roots)
 esrc=[3<<(6+2*t)for t in roots]
 ledges=[(i,j)for i,j in combinations(who,2)if K[i,j]]
 mats=[()]+[((i,j),)for i,j in combinations(range(4),2)]+[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
 for ca,cb in product(capsA,capsB):
  t=root-fpack(ca)-fpack(cb)
  if (ca&cb).bit_count()>2:continue
  for u in pp:
   v=t-u
   if v<u or v not in pp:continue
   for pair1,pair2 in product(pp[u],pp[v]):
    col=tuple(sorted(pair1+pair2));canonical=(col[:2],col[2:])
    if sorted(canonical)!=sorted([pair1,pair2]):continue
    masks=col+(ca,cb)
    if max((a&b).bit_count()for a,b in combinations(masks,2))>2:continue
    # Sum digit identity; four singles and two caps produce no carry in base 8.
    assert sum(fpack(q)for q in masks)==root
    classes+=1;M0=hull+sum((q&named).bit_count()for q in masks);add=e-M0
    if not 0<=add<=2:continue
    oldhits=[(q&maskK[r]).bit_count()for q in masks]
    if any(q>1 for q in oldhits)or oldhits[4:]!=[1,1]:continue
    for mt in mats:
     if len(mt)!=add or any(oldhits[j]for ij in mt for j in ij):continue
     if any((col[i]&col[j]).bit_count()!=1 for i,j in mt):continue
     c=0;alive=True
     for em in esrc:
      a=(em&-em).bit_length()-1;b=a+1
      js=[not(q&em)for q in masks];inc=[i for i in who if not(maskK[i]&em)]
      if len(inc)+sum(js)!=5:alive=False;break
      ed=1+sum(i in inc and j in inc for i,j in ledges)+sum(sum(q>>i&1 for i in inc)for j,q in enumerate(masks) if js[j])+sum(js[i]and js[j]for i,j in mt)
      if not 2<=ed<=3:alive=False;break
      c+=ed==2
     if alive:
      best=min(best,c);grid[c]+=1
      if not best:return 0

 return best

def main():
 raw=list(boards.rec([],list(range(64))))
 assert len(pf)==len(raw)==778 and sum(z[0]=='left'for z in pf)==313
 hist=collections.Counter();sh=collections.Counter();out=[];checked=0
 for i,(roles,g)in enumerate(raw):
  if pf[i][0]!='left':continue
  checked+=1;assert calc(i,g)==[3,4,3]
  ms=list(map(int,rows.span(rows.start(g))[0]));M,V,occ=prep(i,g,ms)
  co=collections.Counter();best=99
  for j,_,tag,K,L,ex in occ:
   costs=[]
   for p in (1,3,5):
    least=99
    for dat in extern(K,L,ex,M,V,p):
     a=side(K,p,1,dat,M)
     if a==99:continue
     b=side(K,p,-1,dat,M)
     if b!=99:least=min(least,a+b)
    if least==99:break
    costs.append(least)
   if len(costs)==3:
    n=sum(costs);co[n]+=1;best=min(best,n)
  hist[best]+=1;sh[len([h for h in (3,4,7,8)if roles[h].bit_count()==1]),best]+=1
  out.append((i,len(occ),best,sorted(co.items())))
  print('FRAME',*out[-1],flush=True)
 print('TOTAL',checked,sorted(hist.items()),sorted(sh.items()),flush=True)
 assert checked==313 and hist=={10:180,99:133}
 import hashlib,json
 digest=hashlib.sha256(json.dumps(out,separators=(',',':')).encode()).hexdigest()
 print('complete ordered profile digest',digest)
 assert digest=='38dd6afdf000f8a8a7c90278d6e5c929e5e6601ac3e27d9b1c54b9ba507bc03d'
if __name__=='__main__':main()
