"""Independent, exact two-site projected Gram and cap check. Python standard library."""
from itertools import combinations,product
from math import comb,lcm
from pathlib import Path
from functools import lru_cache
import json,gzip,base64,runpy,sys
here=Path(__file__).resolve().parent
mod=runpy.run_path(str(here/'generate.py'))
s0='01121220211111112111111111111112'
def reps():
 n=tuple(map(int,s0)); M=mod['maps'](n);U=mod['configs'](n);a=[]
 while U:
  sig=min(U);a.append(sig);orb={tuple(sig[v]for v in p)for p in M};assert orb<=U;U-=orb
 assert len(a)==6
 return a
def frame(c):
 n=list(map(int,s0))
 d=[[1-2*(s>>i&1)for i in range(5)]for s in range(32)]+[[0]*5 for u in range(4)]+[[2*(1 if u<5 else -1)*int(u%5==i)for i in range(5)]for u in range(10)]
 z=[-1]*32+[2,-2,0,0]+[0]*10
 h=next(i for i in range(5)if abs(sum(c[u]*d[u][i]for u in range(32)))==14)
 J=[i for i in range(5)if i!=h]
 ori=next(t for t in product((1,-1),repeat=5)if t[J[0]]==1 and sum(c[u]*d[u][h]for u in range(32))*t[h]==14 and all(sum(c[u]*d[u][i]*d[u][j]for u in range(32))*t[i]*t[j]==-2 for i,j in combinations(J,2)))
 d=[tuple(u*v for u,v in zip(x,ori))for x in d]
 assert all(v in(0,1)for v in c)
 C=[s for s in range(32)if c[s]]+[33]
 ty=[v for v in range(32)if n[v]>c[v]]+list(range(36,46))+[32,33,34]
 N={v:n[v]-c[v] for v in ty if v<32}|{v:1 for v in range(36,46)}|{32:3,33:6,34:36}
 assert len(C)==15 and sum(N.values())==77
 axes=[]
 for i,j in combinations(range(5),2):
  for si,sj in product((-1,1),repeat=2):
   y=tuple((si*x[i]+sj*x[j])//2 for x in d)
   axes.append((y,y,i in J and j in J and si!=sj,(i,j,si,sj)))
 xh=tuple((z[v]-d[v][h])//2 for v in range(46))
 for s in (1,-1):
  axes.append((tuple(s*(a+1)for a in xh),tuple(s*a for a in xh),False,None))
 return d,z,h,J,C,ty,N,axes
den=lcm(354*186-126**2,38*60)
def cross(a,b):
 # scaled by den: 21*g(a)^t Q^-1*g(b) with g reordered z,high,four low.
 az,ah,*al=a;bz,bh,*bl=b
 return 21*((den//(354*186-126**2))*(186*az*bz-126*(az*bh+ah*bz)+354*ah*bh)+(den//(38*60))*(38*sum(i*j for i,j in zip(al,bl))-7*sum(al)*sum(bl)))
def master(c):
 d,z,h,J,C,ty,N,ax=frame(c);H=tuple(C);blocks=[];bas=[]
 eq=[N[v]for v in ty];idx={v:i for i,v in enumerate(ty)}
 for i,u in enumerate(C):
  bas.append(len(eq));eq.extend([14,*(-4*x for x in d[u]),-4*z[u]-8,*[2]*i])
 urhs=[];ix=[]
 for a,y,sh,key in ax[:40]:
  di=None
  if sh:di=len(urhs);urhs.append(1)
  si=len(urhs);urhs.append(2);ix.append((di,si))
 for p in range(5):
  for I in combinations(range(15),p):
   B=tuple(C[i]for i in I);mask=sum(1<<i for i in I);hZ=4-p
   cs=tuple(sum(d[u][j]for u in B)for j in range(5));bs=sum(z[u]for u in B)
   shoren=tuple(sum(a[u]==1 for u in B)+hZ*(a[34]==1)for a,_,_,_ in ax)
   blocks.append((I,mask,hZ,cs,bs,shoren))
 vs=[]
 for v in ty:
  for I,mask,hZ,cs,bs,shoren in blocks:
   if v<32 and any(C[i]<32 and (C[i]^v).bit_count()<=1 for i in I):continue
   gon=tuple(3*x+y-2*(j==h)for j,(x,y)in enumerate(zip(d[v],cs)))
   low=tuple(gon[j]for j in J)
   if max(low)-min(low)>4:continue
   xg=(3*z[v]+bs+4,gon[h],*low);diag=6*den-cross(xg,xg)
   if diag<0:continue
   if any(num>1 and a[1][v]==1 for num,a in zip(shoren,ax)):continue
   if any(abs(gon[i]-gon[j])==4 and abs(gon[k]-gon[l])==4 for i,j in combinations(J,2)for k,l in combinations([t for t in J if t not in(i,j)],2)):continue
   eql=[(idx[v],1)]
   for ii,i in enumerate(I):
    b=bas[i];eql.append((b,1));eql.extend((b+1+j,d[v][j])for j in range(5)if d[v][j]);eql.append((b+6,z[v]))
    eql.extend((b+7+j,1)for j in I[:ii])
   ubl=[]
   for a,((i,j,si,sj),(di,ui)) in enumerate(zip((e[3]for e in ax[:40]),ix)):
    if di is not None and si*gon[i]+sj*gon[j]==4:ubl.append((di,1))
    if ax[a][1][v]==1 and shoren[a]:ubl.append((ui,shoren[a]))
   vs.append((v,I,mask,hZ,xg,gon,diag,eql,ubl,tuple(t if y[v]==1 else 0 for t,(_,y,_,_)in zip(shoren,ax))))
 return (eq,urhs,vs,d,z,h,J,C,ty,N,ax)
def check(masterdata,q,no,price,debug=False):
 eq,urhs,vs,d,z,h,J,C,ty,N,ax=masterdata
 assert N[q]==1
 qs=[row for row in vs if row[0]==q];x=qs[no];_,I0,mask0,h0,g0,F0,ss0,*rest=x
 # Distinguish the h0 zero vertices in the actual q block inside C.
 rb=eq+[10,-4*z[q]-8-sum(z[C[i]]for i in I0)]+[-4*d[q][j]-sum(d[C[i]][j]for i in I0)for j in range(5)]
 rb.extend(2-int(i in I0)for i in range(15));rb.extend([h0,2*(7-h0),14*h0]+[2*h0]*15+[2*comb(h0,2),2*h0*(7-h0)])
 st=len(rb);rb.extend(urhs+[2]*len(ax))
 p=[0]*len(rb)
 if not debug:
  assert len({i for i,v in price})==len(price)
  for i,v in price:
   assert type(i)==type(v)==int and 0<=i<len(rb)and v and(i<st or v>0);p[i]=v
  gap=-sum(i*j for i,j in zip(p,rb));assert gap>0
 else:gap=0
 off=len(eq);uoff=st+len(urhs)
 @lru_cache(None)
 def tri(u,v):
  m=[d[u][i]+d[q][i]+d[v][i]for i in range(5)]
  if sum(sorted(map(abs,m))[-2:])>2:return False
  zm=z[u]+z[q]+z[v]
  return zm+max(map(abs,m))<=2 and zm-max(map(abs,m))>=-4 and all(abs(a[u]+y[q]+y[v])<=1 for a,y,sh,key in ax[-2:])
 kept=0;low=None
 for v,I,mask,nZ,g,F,ss,eqv,ubv,yedges in vs:
  base=sum(p[i]*t for i,t in eqv)+sum(p[st+i]*t for i,t in ubv)+sum(p[uoff+i]*a for i,a in enumerate(yedges))
  om=(mask&mask0).bit_count()
  sf=cross(g0,g)
  for t in range(max(0,nZ+h0-7),min(nZ,h0)+1):
   for ep in (0,1):
    if v==q:
     if mask!=mask0 or t!=h0 or ep:continue
    else:
     if om+t>2-ep or ss*ss0 <(den*(1-3*ep-om-t)-sf)**2:continue
     if any(abs((F[i]-F[j])*(1 if F0[i]>F0[j]else -1)//2+ep)>1 for i,j in combinations(J,2)if abs(F0[i]-F0[j])==4):continue
     if ep:
      if v<32 and q<32 and (v^q).bit_count()<=1:continue
      if any(not tri(C[i],v)for i in I if i in I0)or(t and not tri(34,v)):continue
    val=base+ep*(p[off]+z[v]*p[off+1]+sum(d[v][j]*p[off+2+j]for j in range(5))+sum(p[off+7+i]for i in I)+p[off+22]*t+p[off+23]*(nZ-t))
    val+=t*p[off+24]+t*sum(p[off+25+i]for i in I)+comb(t,2)*p[off+40]+t*(nZ-t)*p[off+41]
    if ep:val+=sum(p[uoff+i]for i,(_,y,_,_)in enumerate(ax)if y[q]==y[v]==1)
    assert debug or val>=0,(q,no,v,I,t,ep,val)
    kept+=1;low=val if low is None else min(low,val)
 return kept,gap,low,len(qs)
if __name__=='__main__':
 R=reps();args=[a for a in sys.argv[1:]if not a.startswith('-')];files=sorted(here.glob('pin-*.b64')); src=None
 if '--explore' in sys.argv:src=Path(args.pop(0))
 if files:
  prices=json.loads(gzip.decompress(base64.b64decode(b''.join(p.read_bytes()for p in files),validate=True)))
 totals=0;cols=0;low=None
 for k in map(int,args or(1,3,4,5)):
  m=master(R[k]);q={1:16,3:16,4:31,5:6}[k];qs=[r for r in m[2]if r[0]==q];assert len(qs)==(12 if k in(1,3)else 6)
  for no in range(len(qs)):
   if src:
    fn=src/f'oa14pin-{k}-{no}.json'
    if not fn.exists():continue
    price=json.loads(fn.read_text())
   else:price=prices.pop(f'{k}-{no}')
   wc,g,mn,_=check(m,q,no,price);print(k,no,q,wc,g,mn,flush=True);assert mn>=0
   cols+=wc;totals+=1;low=g if low is None else min(low,g)
 if not src:assert not prices and totals==36
 print('CHECK',totals,cols,low,flush=True)
