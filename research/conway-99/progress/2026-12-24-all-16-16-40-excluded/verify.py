
import json,sys,time
from itertools import combinations
from collections import Counter
N0=[53,77,83,106,154,166,169,212];N=[sum(((v>>i)&1)<<(8+j)for j,v in enumerate(N0))for i in range(8)]+N0
def frame(R):
 a,b,c,d,sharedR=R;I=[i for i in range(16)if (a^b)>>i&1];Km=set(sharedR);m={v:k for k,v in zip(I,sharedR)};t=16
 for v in range(16):
  if v not in m:m[v]=t;t+=1
 n0=t;nd=2+len(I)//2;n=n0+nd;fixed=[0]*n;maybe=[(1<<n)-1-(1<<i)for i in range(n)]
 for lab in [list(range(16)),[m[j]for j in range(16)]]:
  for j,u in enumerate(lab):
   for l,v in enumerate(lab):
    if N[j]>>l&1:fixed[u]|=1<<v
    else:maybe[u]&=~(1<<v)
 Q=[(1 if i<8 else -1) if i<16 else 0 for i in range(n)];T=[0]*n;W=[0]*n
 for j in range(16):T[m[j]]=1 if j<8 else -1
 for i in range(16):W[i]=0 if i in I else Q[i]*(2*((a>>i)&1)-1)
 for j in range(16):
  if j not in Km:W[m[j]]=T[m[j]]*(2*((c>>j)&1)-1)
 for j in range(nd):W[n0+j]=2 if j<nd//2 else -2
 F=[Q,T]+[[(w+s*x+z*y)//2 for w,x,y in zip(W,Q,T)]for s in [-1,1]for z in [-1,1]]
 assert all(set(q)<=set([-1,0,1])for q in F)and all(sum(q)==0 for q in F)
 assert [sum(v*v for v in q)for q in F]==[16,16,18,18,18,18]
 Fm=[]
 for g in F:
  A=sum(1<<j for j,v in enumerate(g)if v==1);B=sum(1<<j for j,v in enumerate(g)if v==-1);Fm.append((A,B))
  for i,v in enumerate(g):maybe[i]&=~(A if v==1 else (B if v==-1 else 0))
 return F,Fm,fixed,maybe
def propf(F,Fm,FIX,MAY):
 n=len(FIX);V=range(n);M=list(MAY);X=list(FIX)
 def add(i,m,yes):
  if not m:return False
  if yes:X[i]|=m
  else:M[i]&=~m
  b0=1<<i
  while m:
   bm=m&-m;j=bm.bit_length()-1;m-=bm
   if yes:X[j]|=b0
   else:M[j]&=~b0
  return True
 for k in range(99):
  ch=False
  for i in V:
   if X[i]&~M[i] or X[i].bit_count()>14:return None
   for j,(A,B) in enumerate(Fm):
    u=F[j][i];loA=(X[i]&A).bit_count();hiA=(M[i]&A).bit_count();loB=(X[i]&B).bit_count();hiB=(M[i]&B).bit_count()
    if u:ma=mi=(4 if u==-1 else 0);mb=mb0=(4 if u==1 else 0)
    else:
     mi=mb0=max(loA,loB);ma=mb=min(hiA,hiB,2+(j>=2))
    if mi>ma or loA>ma or hiA<mi or loB>mb or hiB<mb0:return None
    for mask,lo,hi,least,most in [(A,loA,hiA,mi,ma),(B,loB,hiB,mb0,mb)]:
     opt=(M[i]^X[i])&mask
     if lo==most:ch|=add(i,opt,False)
     elif hi==least:ch|=add(i,opt,True)
   # All genuine site neighbourhoods induce a matching, even inside the core.
   wi=X[i]
   while wi:
    v=wi&-wi;wi^=v;j=v.bit_length()-1;cc=X[i]&X[j]
    if cc.bit_count()>1:return None
    if cc:
     # Every potential further common neighbour is forbidden on the other edge.
     ch|=add(i, (M[i]^X[i])&X[j],False);ch|=add(j,(M[j]^X[j])&X[i],False)
   for j in range(i):
    c=(X[i]&X[j]).bit_count()
    if c+((X[i]>>j)&1)>2:return None
    if c==2:
     if M[i]>>j&1:ch|=add(i,1<<j,False)
     ch|=add(i,(M[i]^X[i])&X[j],False);ch|=add(j,(M[j]^X[j])&X[i],False)
  if not ch:return X,M
 raise Exception('convergence')

def nativetabs(row):
 a,b,c,d,rv=row;I=[i for i in range(16)if (a^b)>>i&1]; mp={j:i for i,j in zip(I,rv)};t=16
 for j in range(16):
  if j not in mp:mp[j]=t;t+=1
 qa=tuple(range(16));ra=tuple(mp[i]for i in range(16));F,Fm,X,M=frame(row)
 z=propf(F,Fm,X,M)
 if z is None:return None
 X,M=z
 out=[]
 for k,(axis,fields)in enumerate([(qa,[4,5]),(ra,[3,5])]): # f signs: --,-+,+-,++; q+: f+- and f++; r+: f-+,f++.
  support=set(axis);A,B=Fm[k];g=F[k];ax=A|B
  for m in fields:
   leafs=[i for i,f in enumerate(F[m])if f and i not in support]
   groups=[]
   for sign in [1,-1]:
    vs=[i for i in leafs if F[m][i]==sign];assert len(vs)==5
    native=[j for j in axis if not F[m][j] or F[m][j]==-sign]
    # True opposite private neighbour demand at native i; if f!=0, four opposite minus true same-axis opposite f contacts, else use the complementary source g-f.
    rem=[]
    for j in axis:
     if F[m][j]==sign:continue
     if F[m][j]==-sign:
      cnt=sum(1 for v in axis if X[j]>>v&1 and F[m][v]==sign)
      rem.append((j,4-cnt))
     elif g[j]==sign: # complementary that is sign: private f has sign and companion -sign
      cnt=sum(1 for v in axis if X[j]>>v&1 and g[v]-F[m][v]==-sign)
      rem.append((j,4-cnt))
    assert len(rem)==8 and sorted(d for j,d in rem)==[1,1,1,1,1,1,2,2]
    allowed=sum(1<<j for j,d in rem);words=[0]
    for pp in combinations([j for j,d in rem if g[j]==1],1):
     for nn in combinations([j for j,d in rem if g[j]==-1],1):words.append(sum(1<<j for j in pp+nn))
    for word in H2WORDS:
     ww=sum(1<<axis[j]for j in range(16)if word>>j&1)
     if not ww&~allowed:words.append(ww)
    targets=[set(w for w in words if not((X[x]&ax)&~w) and not(w&~M[x]))for x in vs];ar=[]
    def gen(v,vec,cnt):
     if v==5:
      if cnt==[dd for j,dd in rem]:ar.append(tuple(vec))
      return
     for w in targets[v]:
      if w.bit_count()==4 and any(u.bit_count()==4 for u in vec)or not w and 0 in vec:continue
      nc=[n+(w>>j&1)for n,(j,dd)in zip(cnt,rem)]
      if all(n<=dd<=n+4-v for n,(j,dd)in zip(nc,rem)):gen(v+1,vec+[w],nc)
    gen(0,[],[0]*8);groups.append((vs,ar))
   out.append((ax,groups))
 return out

from collections import defaultdict
def sidejoin(u,v):
 (ua,U),(va,V)=u,v;shared=sorted(set(ua)&set(va));allv=sorted(set(ua)|set(va));sharedU=[ua.index(i)for i in shared];sharedV=[va.index(i)for i in shared];idx=defaultdict(list)
 for x in U:idx[tuple(x[i]for i in sharedU)].append(x)
 arr=[]
 for y in V:
  for x in idx[tuple(y[i]for i in sharedV)]:
   z=dict(zip(ua,x));z.update(zip(va,y));arr.append((tuple(z[j]for j in allv),any(w.bit_count()==4 for w in x),any(w.bit_count()==4 for w in y)))
 return allv,arr
def axpairs(row):
 t=nativetabs(row);out=[]
 for j in (0,2):
  t1=t[j][1];t2=t[j+1][1];a,A=sidejoin(t1[0],t2[0]);b,B=sidejoin(t1[1],t2[1])
  pairs=[(u,v)for u,h1,h2 in A for v,k1,k2 in B if not((h1 and k1) or(h2 and k2))]
  out.append((a,b,pairs))
 return out
pc=int.bit_count
def pre(X,F):
 for i,j in combinations(range(len(X)),2):
  if pc(X[i]&X[j])+(X[i]>>j&1)>2:return 'codegree'
 H=[]
 for j,(p,n)in enumerate(F):
  th=2+(j>=2)
  ids=[i for i,x in enumerate(X)if not((p|n)>>i&1)and pc(p&x)==th]
  if any(pc(x&p)>th for i,x in enumerate(X)if not((p|n)>>i&1)):return 'height'
  if len(ids)>(8 if j<2 else 1):return 'number'
  for i in ids:
   if j<2:
    if any(X[i]>>v&1 for v in ids):return 'HH'
   else:
    sm=X[i]&(p|n)
    if any(pc(X[k]&sm)!=1 for k in range(len(X))if sm>>k&1):return 'matching'
    if any(pc(X[k]&p)>=2 for k in range(len(X))if X[i]>>k&1 and not((p|n)>>k&1)):return 'contact'
  H.append(ids)
 return H


from pathlib import Path
import subprocess
doc=json.loads(subprocess.check_output(['node',str(Path(__file__).with_name('generate.cjs'))],text=True));H2PRO=doc['H2PRO'];H2WORDS=sorted(set(sum(H2PRO,[])));cases=doc['cases']

def axes(row):
 a,b,c,d,R=row;G=[i for i in range(16)if (a^b)>>i&1];mp=dict(zip(R,G));t=16
 for i in range(16):
  if i not in mp:mp[i]=t;t+=1
 return [list(range(16)),[mp[i]for i in range(16)]]
def pi_legal():
 need=defaultdict(int)
 for p,h in enumerate(H2PRO):
  for w in h:need[w,1]|=1<<p
  for i in range(8):
   for j in range(8,16):
    w=(1<<i)|(1<<j);n=2-(N[i]>>j&1)-sum((x&w)==w for x in h)
    for k in range(1,n+1):need[w,k]|=1<<p
 return need
ALLH=(1<<1820)-1; NEED=pi_legal()
def joint_native(row,needpi=True):
 F,S,X,M=frame(row);ax=axes(row);B=[sum(1<<j for j in t)for t in ax];I=B[0]&B[1];only=[[x for x in l if not(I>>x&1)]for l in ax];ds=[x for x in range(len(X))if not (B[0]|B[1])>>x&1];V=range(len(X)); rec=[[],[]]
 pps=axpairs(row)
 for k in range(2):
  a,b,PP=pps[k];kd={};cache={};other=only[1-k];alt={x:i for i,x in enumerate(ax[k])}
  for u,v in PP:
   z=dict(zip(a+b,u+v))
   if needpi:
    counts=tuple(sorted(Counter(w for w in u+v if w).items()))
    if counts not in cache:
     ok=ALLH
     for w,num in counts:
      if w not in kd: kd[w]=sum(1<<alt[j]for j in ax[k]if w>>j&1)
      ok&=NEED[kd[w],num]
      if not ok:break
     cache[counts]=bool(ok)
    if not cache[counts]:continue
   key=(tuple(z[y]&(B[0]^I) for y in only[1])if k==0 else tuple(sum(1<<x for x in only[0]if z[x]>>y&1)for y in only[1]),tuple(z[h]&I for h in ds))
   rec[k].append((key,z))
 idx=defaultdict(list)
 for ky,z in rec[1]:idx[ky].append(z)
 out=[]
 for ky,z in rec[0]:
  for v in idx.get(ky,[]):
   g=list(X)
   for dic in (z,v):
    for j,w in dic.items():
     g[j]|=w
     while w:
      u=w&-w;w^=u;g[u.bit_length()-1]|=1<<j
   out.append(tuple(g))
 return out,tuple(map(len,rec)),len(ds)
def fill(rows,src):
 F,S,_,_=frame(src);Q,T=axes(src);n=len(F[0]);num=len(src[-1]);d=2+num//2;D=list(range(n-d,n));options=[(j,k)for j,k in combinations(D,2) if all(f[j]*f[k]<=0 for f in F)];surv=[];tot=0
 for base in rows:
  for o in range(1<<len(options)):
   X=list(base)
   for i,(j,k)in enumerate(options):
    if o>>i&1:X[j]|=1<<k;X[k]|=1<<j
   if not all((x&p).bit_count()-(x&m).bit_count()==-4*f[i] for f,(p,m)in zip(F,S)for i,x in enumerate(X)):continue
   tot+=1
   rs=pre(X,S)
   if type(rs)!=str:surv.append(tuple(X))
 return list(set(surv)),tot

from itertools import permutations,product
def perm16():
 # Efficient C8 aut: precompute 8! permutations externally or reconstruct via local positive co-neighbor symmetric cycle.
 out=[]
 for p in permutations(range(8)):
  z=tuple(sum(1<<p[i]for i in range(8)if m>>i&1)for m in N0)
  for fl,J in [(0,N0),(1,[x>>8 for x in N[:8]])]:
   if not all(x in J for x in z):continue
   pp=[i+8*fl for i in p]+[J.index(x)+8*(1-fl) for x in z]
   assert all(sum(1<<pp[j] for j in range(16)if N[i]>>j&1)==N[pp[i]] for i in range(16));out.append(pp)
 assert len(out)==16;return out
AUT=perm16()
def maps(row,tar):
 if len(row[-1])!=len(tar[-1]):return []
 ax=axes(row);bt=axes(tar);F,_,_,_=frame(row);G,_,_,_=frame(tar);w=[int(x+y) for x,y in zip(F[2],F[5])];g=[x+y for x,y in zip(G[2],G[5])];n=len(w);m=max(ax[0]+ax[1])+1;ar=[]
 for A,B in (bt,bt[::-1]):
  for p,q in product(AUT,repeat=2):
   ys={};ok=True
   for src,dst,perm in [(ax[0],A,p),(ax[1],B,q)]:
    for i in range(16):
     x=src[i];y=dst[perm[i]]
     if x in ys and ys[x]!=y:ok=False;break
     ys[x]=y
    if not ok:break
   if not ok or len(set(ys.values()))!=m:continue
   for h in [-1,1]:
    if any(g[y]!=h*w[x] for x,y in ys.items()):continue
    dp=[x for x in range(m,n)if w[x]==2];dn=[x for x in range(m,n)if w[x]==-2]
    ag=[x for x in range(m,n)if g[x]==2*h];bg=[x for x in range(m,n)if g[x]==-2*h]
    for aa,bb in product(permutations(ag),permutations(bg)):
     z=ys|dict(zip(dp,aa))|dict(zip(dn,bb));ar.append(tuple(z[i]for i in range(n)))
 return sorted(set(ar))

def ims(X,p):
 out=[0]*len(X)
 for i,x in enumerate(X):
  while x:
   b=x&-x;x^=b;out[p[i]]|=1<<p[b.bit_length()-1]
 return tuple(out)
def orbital(zz,tr):
 ss=set(zz);rs=[]
 while ss:
  x=min(ss);orbit={ims(x,g)for g in tr}
  assert orbit<=ss,(len(orbit-ss),len(ss));ss-=orbit;rs.append(x)
 return rs
def eps(X,S,ax):
 n=len(X);a,b=ax;isec=set(a)&set(b);J=sum(1<<j for j in isec);others=[j for j in range(n)if j not in a+b]
 def raw(axis):
  pp=[sum(1<<x for x in z) for k in range(3)for z in combinations(axis[:8],k)];nn=[sum(1<<x for x in z)for k in range(3)for z in combinations(axis[8:],k)]
  return[p|m for p in pp for m in nn if pc(p)==pc(m)]
 B=defaultdict(list)
 for y in raw(b):B[y&J].append(y)
 dz=[sum(1<<h for h in z)for j in range(len(others)+1)for z in combinations(others,j)]
 # enumerate actual 016-H2 words; a pair on each shore must be one of the 8 deficit pairs, not any one of 28 choices.
 W=[{sum(1<<axis[i]for i in range(16)if z>>i&1)for z in H2WORDS}for axis in ax]
 out=set()
 for y in raw(a):
  if pc(y)==4 and y not in W[0]:continue
  for z in B[y&J]:
   if pc(z)==4 and z not in W[1]:continue
   for r in dz:
    h=y|z|r
    if all(pc(h&p)==pc(h&m)<=2+(i>=2)for i,(p,m)in enumerate(S)):out.add(h)
 return sorted(out)
def fastprep(row):
 F,S,X,M=frame(row);n=len(X);ax=axes(row);ms=eps(X,S,ax)
 ncol=len(ms);bs=[0]*n;wv=[];hbits=[[0]*4 for k in range(6)];P=list(combinations(range(n),2));pairidx={p:i for i,p in enumerate(P)}
 for j,y in enumerate(ms):
  u=y;t=1<<j;vv=[]
  while u:
   b=u&-u;u^=b;i=b.bit_length()-1;bs[i]|=t;vv.append(i)
  wv.append(vv)
  for k,(p,m)in enumerate(S):hbits[k][pc(y&p)]|=t
 BP=[bs[i]&bs[j]for i,j in P];allb=(1<<ncol)-1
 return ms,bs,wv,hbits,P,pairidx,BP,allb
def avail(X,S,D):
 ms,bs,wv,hb,P,ix,BP,allb=D;n=len(X)
 demand=[2-(X[i]>>j&1)-pc(X[i]&X[j])for i,j in P];flt=allb;H=pre(X,S);assert isinstance(H,list)
 for b,d in zip(BP,demand):
  if d==0:flt&=~b
 for k,h in enumerate(H):
  if k>=2 and h:flt&=~hb[k][3]
  for i in h:flt&=~(bs[i]&(hb[k][2]|hb[k][3]))
 for i,x in enumerate(X):
  # At most two independent common neighbours of core site i and new outside point; if adjacent then at most one.
  seen=one=two=0
  while x:
   v=x&-x;x^=v;d=bs[v.bit_length()-1];seen|=two&d;two|=one&d;one|=d
  flt&=~(seen|(two&bs[i]))
 if any(d and not (flt&b)for d,b in zip(demand,BP)):return 'missing',None
 hmask=[sum(1<<i for i in a)for a in H]
 d=[99-n,*[14-pc(x)for x in X],*demand,8-len(H[0]),8-len(H[1])];L=len(d);d.extend(1-len(h)for h in H[2:]);cs=[];masks=[]
 while flt:
  t=flt&-flt;flt-=t;j=t.bit_length()-1;y=ms[j];v=wv[j];Hj=[pc(y&p)for p,m in S];clean=True
  for k,(p,m)in enumerate(S[2:],2):
   if Hj[k]!=3:continue
   if hmask[k] or any(pc(X[z]&y&(p|m))!=1 if (p|m)>>z&1 else pc(X[z]&p)>=2 for z in v):clean=False;break
  if not clean:continue
  rs=[0]+[1+i for i in v]+[1+n+ix[i,k]for i,k in combinations(v,2)]
  for k,h in enumerate(Hj):
   if (k<2 and h==2)or(k>=2 and h==3):rs.append(L-2+k)
  cs.append(rs);masks.append(y)
 occ=set().union(*map(set,cs)); 
 if any(k not in occ and dd for k,dd in enumerate(d[:L])):return 'missing',None
 if prop(cs,d,L) is None:return 'integral',None
 return 'HOLD',(cs,d,L,masks)
def prop(cols,rhs,L):
 n=len(cols); by=[[]for _ in rhs]
 for j,rows in enumerate(cols):
  for i in rows:by[i].append(j)
 lo=[0]*n;hi=[min(rhs[i]for i in rows)for rows in cols]
 for _ in range(60):
  ch=False
  for i,js in enumerate(by):
   mn=sum(lo[j]for j in js);mx=sum(hi[j]for j in js)
   if mn>rhs[i]or(i<L and mx<rhs[i]):return None
   for j in js:
    a=max(lo[j],rhs[i]-mx+hi[j])if i<L else lo[j];b=min(hi[j],rhs[i]-mn+lo[j])
    if a>b:return None
    if a>lo[j]or b<hi[j]:lo[j]=a;hi[j]=b;ch=True
  if not ch:break
 return [cols[j]for j in range(n) if hi[j]>lo[j]],[rhs[i]-sum(lo[j]for j in js)for i,js in enumerate(by)],[hi[j]-lo[j]for j in range(n)if hi[j]>lo[j]]


from pathlib import Path
import subprocess,base64,gzip
encoded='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'
prices=json.loads(gzip.decompress(base64.b64decode(encoded)))
assert set(prices)=={'7','11','12'}
def verify_price(o,item):
 cols,rhs,L,ms=o;ty,z=item
 if ty=='c':cs,d,ub=cols,rhs,None
 else:
  assert ty=='b';cs,d,ub=prop(cols,rhs,L)
 p=[0]*len(d);seen=set()
 for i,v in z:
  assert type(i)==type(v)==int and 0<=i<len(d)and i not in seen;seen.add(i);p[i]=v
 assert all(v>=0 for v in p[L:])
 w=[sum(p[i]for i in c)for c in cs];cost=sum(x*y for x,y in zip(p,d))
 if ub is not None:cost+=sum(u*max(0,-v)for u,v in zip(ub,w))
 else:assert all(v>=0 for v in w)
 assert cost<0;return cost
active=[i for i,r in enumerate(cases)if propf(*frame(r)) is not None]
assert active==[1,2,4,7,8,11,13,14]
blocks=[(1,[1,4]),(2,[2,7,8,13]),(11,[11,14])];assert sorted(j for _,a in blocks for j in a)==active
summary=Counter();left=set()
for i,jj in blocks:
 row=cases[i]
 assert all(maps(row,cases[j])for j in jj)
 X,nums,d=joint_native(row);real,nh=fill(X,row)
 tr=maps(row,row);R=orbital(real,tr)
 assert (len(X),nh,len(real),len(R),len(tr))=={1:(43520,43136,10624,353,32),2:(12032,12032,2304,164,16),11:(10272,9856,348,16,32)}[i]
 F,S,_,_=frame(row);D=fastprep(row);cnt=Counter()
 for j,z in enumerate(R):
  status,info=avail(z,S,D)
  if status=='HOLD':
   assert i==11 and str(j)in prices
   value=verify_price(info,prices[str(j)]);left.add(str(j));status='strict';print('strict',i,j,value,flush=True)
  cnt[status]+=1
 summary.update(cnt);print('frame',i,'coverage',len(R),dict(cnt),flush=True)
assert left==set(prices) and summary=={'missing':482,'integral':48,'strict':3}
print('PASS all intersecting (16,16,40) boxes impossible',dict(summary))

