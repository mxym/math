import numpy as np, itertools, subprocess, json, functools
from pathlib import Path
from population import board
QW=np.array([-1]*4+[1]*4)
qs=np.array([1]*4+[2]*4)
PROFILE=()
def topologies():
 def cyc(a,n):return [(a+i,a+(i+1)%n)for i in range(n)]
 out={0:[],1:cyc(0,4),2:cyc(0,8),3:cyc(0,3)+cyc(3,5),4:cyc(0,4)+cyc(4,4)}
 for j,arms in enumerate([(2,3,4,5,6,7,8,9),(2,3,4,6,5,7,8,9),(2,6,3,7,4,8,5,9)]):
  out[5+j]=[(int(k>=6),k)for k in range(2,10)]+list(zip(arms[::2],arms[1::2]))
 return out
def profiles(t):
 out=set()
 for c,edges in topologies().items():
  for mask in range(1024):
   if mask.bit_count()!=t:continue
   p=lambda i:(mask>>i)&1
   e=len(edges);ep=sum(p(i)*p(j)for i,j in edges);a=sum(p(i)!=p(j)for i,j in edges)
   k2=4*t-10+e//2-a
   if k2%2:continue
   k=k2//2
   if k not in range(1 if t==2 else 3):continue
   out.add((e,ep,a,k))
 return sorted(out)

def packet(r,t):
 f,n,g=board(r);f,n,g=map(np.asarray,(f,n,g));w=f@QW;o=w%2;x=g@QW-7*((n*o*w)@f)-2*qs*(2*t-10);y=7*((n*o)@f)+20*qs-g@QW
 assert not (x%2).any() and not (y%2).any()
 return g,x//2,y//2
def att(t,j,r,pr,basemasks=None):
 s,n,g=board(r);s=np.array(s);n=np.array(n);g=np.array(g);nb=len(n);W=s@QW;ps=W==1;ms=W==-1;os=ps|ms;Is=W==-2
 assert basemasks is not None; E=basemasks
 e,ep,a,k=pr;_,xf,yf=packet(r,t);xx=57+t+2*t*t-14*k;yy=117-6*t-7*e//2;xy=83-14*t+7*(2*ep+a-e)//2
 G=np.block([[g,np.c_[xf,yf]],[np.c_[xf,yf].T,np.array([[xx,xy],[xy,yy]])]]);qs10=np.r_[qs,7-t,3]
 ex=[];fr=[]
 for i in range(nb):
  for ta in range(3):
   if os[i] and ((e==0 and ta>0) or e<12 and ta==2 or e==12 and ta==0):continue
   if not os[i]and e==12 and ta==2:continue
   for h in range(min(t,2*ta)+1):
    di=4+2*W[i]+h-ta
    if di<0 or di>=(n[Is].sum()+1)or h>t-int(ps[i])or 2*ta-h>10-t-int(ms[i]):continue
    if Is[i] and (di>min(k,t-2)or di and(ta,h)!=(1,2)):continue
    if 4<=i<8 and ta:continue
    if i<4:
     w0=os&(s[:,i]==-1)
     if 2*ta!=n[w0].sum()or h!=n[w0&ps].sum():continue
    x=(W[i]-3*int(os[i])*W[i]+2*h-2*ta)//2;y=(3*int(os[i])-2*ta-W[i])//2
    ex.append((i,ta,h,di,x,y));fr.append([*s[i],x,y])
 ex=np.array(ex,int);i0,ta,h,di,x,y=ex.T;fg=np.array(fr);N=n[i0];E1=E[np.ix_(i0,i0)].copy();K=len(N);
 if set(i0)!=set(range(nb)):return "MISSING",None
 root=[int(np.flatnonzero(i0==k)[0])for k in range(4)];I=Is[i0]
 for i in range(K):
  for c in range(i+1):
   if I[i]and I[c]and min(di[i],di[c])==0:E1[i,c]&=1
   if i0[i]>=8 and i0[c]>=8:
    if any(fg[i,4+j]<0 and fg[c,4+j]<0 and (not fg[i,:4].any()or not fg[c,:4].any()or fg[i,j]<0 or fg[c,j]<0)for j in range(4)):E1[i,c]&=1
 t0=subprocess.run(['./xyopt'],input=' '.join(map(str,[K,t,*G.ravel(),*fg.ravel(),*E1[np.tril_indices(K)],*root]))+'\n',capture_output=True,text=True,check=True).stdout.strip()
 if t0=='FIELD':return t0,None
 u,si=t0.split();use=np.fromiter(map(int,u),int).astype(bool);EE=np.zeros((K,K),int);EE[np.tril_indices(K)]=np.fromiter(map(int,si),int);EE=EE+np.tril(EE,-1).T
 # If an entire required physical class cannot coexist with a proposed type, that type cannot occur. No other type need be present a priori.
 if set(i0[use])!=set(range(nb)):return 'TYPE',None
 change=True
 while change:
  v=use.copy();ix=np.flatnonzero(use)
  for i in ix:
   for b in range(nb):
    if n[b]-(b==i0[i])<=0:continue
    if not EE[i,ix[i0[ix]==b]].any():v[i]=False;break
  if set(i0[v])!=set(range(nb)):return 'COMPAT',None
  change=np.any(v!=use);use=v
 ix=np.flatnonzero(use);E1=EE[np.ix_(ix,ix)];fg=fg[ix];i0,ta,h,di,x,y=ex[ix].T;N=n[i0];K=len(ix);I=Is[i0];O=os[i0];P=ps[i0];M=ms[i0]
 return "XY",(i0,ta,h,di,x,y,fg,E1)

def pack(t,j,sel):
 r=parent(t,j);s,n,g=board(r);s=np.array(s);n=np.array(n);g=np.array(g)
 D={z[0]:z[3] for l in Path(f'lowtriple-{t}.jsonl').read_text().splitlines() if(z:=json.loads(l))[1]=='LIVE'};eb=np.zeros((len(n),len(n)),int);eb[np.tril_indices(len(n))]=list(map(int,D[j]));eb+=np.tril(eb,-1).T
 oi=np.repeat(np.flatnonzero((s@QW)%2),n[(s@QW)%2!=0]);pm=sum((s[ii]@QW==1)*(1<<o) for o,ii in enumerate(oi));P=[bool(pm>>(i)&1)for i in range(10)]
 pairs=[(i,j)for i in range(10)for j in range(i)];q=[]
 for top,L in json.loads(Path(f'lowographs-{t}-{j}.json').read_text()).items():
  for u in L:
   es=[p for k,p in enumerate(pairs) if u>>k&1];e=len(es);a=sum(P[i]!=P[j] for i,j in es);ep=sum(P[i]and P[j]for i,j in es);pr=(e,ep,a,2*t-5+e//4-a//2)
   q.append((pr,u))
 for k,pr in enumerate(profiles(t)):
  ds=[u for a,u in q if a==pr]
  if not ds or sel>=0 and k!=sel:continue
  fs,dd=att(t,j,r,pr,eb)
  if dd is None: print(t,j,pr,fs,len(ds),flush=True);continue
  ii,ta,h,di,x,y,fg,E=dd;ex=np.c_[ii,ta,h,di,x,y]
  content=' '.join(map(str,[len(n),len(ii),len(ds),t,*pr,*n,*s.ravel(),*oi,*ex.ravel(),*E.ravel(),*ds]))+'\n'
  out=subprocess.run(['./realten'],input=content,text=True,capture_output=True,check=True).stdout
  Path(f'realten-{t}-{j}-{k}.res').write_text(out);print(t,j,pr,len(ds),out.splitlines()[0],flush=True)

@functools.lru_cache(16)
def parent(t,j):
 from parents import parents
 return np.array(next(itertools.islice(parents(t),j,None)),int)
