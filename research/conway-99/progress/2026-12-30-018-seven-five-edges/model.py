from itertools import combinations,combinations_with_replacement as cwr,permutations,product
from pathlib import Path
from functools import lru_cache
from collections import Counter,defaultdict
import itertools as it
import itertools as I
import json
C=json.loads((Path(__file__).resolve().parent/'cores.json').read_text())
@lru_cache(None)
def bits(x):return tuple(i for i in range(18)if x>>i&1)
def bts(a):return sum(1<<i for i in a)
def columns(ms):
 A=list(w<<9 for w in ms)+[sum((w>>i&1)<<j for j,w in enumerate(ms))for i in range(9)]
 E=tuple((i,j)for i in range(18)for j in range(i,18))
 rhs=(81,*(10 if i==j else 2-(A[i]>>j&1)-(A[i]&A[j]).bit_count() for i,j in E))
 eid={v:i+1 for i,v in enumerate(E)}
 def cap(i,j):return rhs[eid[min(i,j),max(i,j)]]
 P=[];r=[]
 for h in range(4):
  a=[[bts(b)for b in it.combinations(range(d,d+9),h)if all(cap(i,j)>0 for i,j in it.combinations(b,2))]for d in (0,9)]
  for p,m in it.product(*a):
   v=p|m
   if any((x&v).bit_count()+(v>>i&1)>2 for i,x in enumerate(A)):continue
   P.append(v);r.append(((0,1),*((eid[i,j],1)for i,j in it.combinations_with_replacement(bits(v),2))))
 K=[]
 for p0 in it.combinations(range(9),3):
  p=bts(p0)
  for m0 in it.combinations(range(9,18),3):
   m=bts(m0)
   if any((A[x]&m).bit_count()!=(1 if p>>x&1 else max(1,min(2,(A[x]&m).bit_count())))for x in range(9)):continue
   if any((A[x]&p).bit_count()!=(1 if m>>x&1 else max(1,min(2,(A[x]&p).bit_count())))for x in range(9,18)):continue
   K.append((p,m))
 return A,cap,P,r,rhs,K
def run(ci):
 A,cap,X,ar,rhs,_=columns(C[ci]);R=[]
 for sh in (0,1):
  L=tuple(range(9*sh,9+9*sh));R0=tuple(range(9-9*sh,18-9*sh))
  for d0 in I.combinations(L,4):
   d=bts(d0); mm=[(A[j]&d).bit_count()for j in R0]
   for h0 in I.combinations(R0,3):
    h=bts(h0);s=d|h
    if sorted((A[i]&h).bit_count()for i in d0)!=[1,1,1,2]or sorted((A[i]&d).bit_count()for i in h0)!=[1,2,2]:continue
    if sorted((A[i]&h).bit_count()for i in L if i not in d0)!=[1,1,1,2,2]or sorted((A[i]&d).bit_count()for i in R0 if i not in h0)!=[1,2,2,2,2,2]:continue
    E=[i for i in L if i not in d0 and (A[i]&h).bit_count()==1]
    Z=[x for x in X if (x&h).bit_count()==2 and x.bit_count()==4 and (x&bts(E)).bit_count()==2]
    # the four neighbors of Z on f,g positives include one cap for each of the two marked H-neighbors,
    # and the other two pay the two common neighbors on the nonedge to the missed H.
    for z in Z:
     known=Counter(A[i]&h for i in bits(z&bts(E)))
     if any(known[1<<j]>1 for j in h0 if z>>j&1):continue
     R.append((d,h,z))
 return R
def model(a,dhz):
 d,h,z=dhz;b0,cap,XX,_,_,_=columns0(a)
 A=[q|((z>>i&1)<<18)for i,q in enumerate(b0)]+[z]
 ids=range(19);pairs=list(cwr(ids,2));ei={p:i+1 for i,p in enumerate(pairs)}
 rhs=[80]+[14-A[i].bit_count()if i==j else 2-(A[i]>>j&1)-(A[i]&A[j]).bit_count()for i,j in pairs];assert min(rhs)>=0
 sp=511 if d&511 else 511<<9;fg=[int(sp>>i&1)*2-1 for i in range(18)]+[0];gg=[(d>>i&1)-(h>>i&1)for i in ids];kk=[2*fg[i]-gg[i]+(A[i]&d).bit_count()-(A[i]&h).bit_count()-(z>>i&1)for i in range(18)]+[1]
 ax=[gg,kk]
 def test(a,v):
  npos=sum(t==1 for t in v);nneg=sum(t==-1 for t in v);
  return (npos==0 and nneg<=4)if a==1 else (nneg==0 and npos<=4)if a==-1 else max(npos,nneg)<=3
 for xx in ax:
  if any(not test(xx[i],[xx[j]for j in ids if A[i]>>j&1])for i in ids):return [],[-1]
 offsets=[]
 for xx in ax:
  offsets.append(len(rhs));rhs.extend([9-xx.count(1),9-xx.count(-1)]+[-4*xx[i]-sum(xx[j]for j in ids if A[i]>>j&1)for i in ids])
 r=[]
 for x in XX:
  for t in (0,1):
   y=x|(t<<18); ii=list(bits(x))+([18]if t else [])
   if any((A[i]&y).bit_count()+(y>>i&1)>2 for i in ids):continue
   c0=[(0,1)]+[(ei[p],1)for p in cwr(ii,2)]
   if any(rhs[j]==0 for j,_ in c0):continue
   for g in (-1,0,1):
    k=2*g+(x&d).bit_count()-(x&h).bit_count()-t
    if abs(k)>1 or not test(g,[gg[i]for i in ii])or not test(k,[kk[i]for i in ii]):continue
    c=list(c0)
    for v,o in zip([g,k],offsets):
     if v:c+=[(o+int(v<0),1)]+[(o+2+i,v)for i in ii]
    r.append(c)
 return r,rhs
@lru_cache(None)
def columns0(a):return columns(a)
def last(ci):
 rr=run(ci);a,cap,*_=columns0(tuple(C[ci]));l=[]
 for d,h,z in rr:
  p=next(i for i in bits(d) if (a[i]&h).bit_count()==2);ha=z&h
  if ha!=a[p]&h or any((a[j]&d).bit_count()!=2 for j in bits(ha)):continue
  miss=h^ha;L=511 if d&511 else 511<<9
  if len([i for i in bits(z&L) if a[i]&miss])!=1:continue
  l.append((d,h,z))
 return l
R=range(8);D=15;H=112;z=7
def hosts():
 B=set()
 for er in it.combinations(range(12),5):
  aa=[0]*7
  for a in er:
   p,h=divmod(a,3);h+=4;aa[p]|=1<<h;aa[h]|=1<<p
  if sorted(a.bit_count()for a in aa[:4])!=[1,1,1,2]or sorted(a.bit_count()for a in aa[4:])!=[1,2,2]:continue
  for hb in it.combinations(range(4,7),2):
   w=bts(hb);a=[x+(1<<7 if w>>i&1 else 0)for i,x in enumerate(aa)]+[w]
   if any((a[i]&a[j]).bit_count()+(a[i]>>j&1)>2 for i,j in it.combinations(R,2)):continue
   sig=[]
   for p in permutations(range(4)):
    for h in permutations(range(4,7)):
     order=p+h+(7,);sig.append(tuple(sum((a[i]>>j&1)<<l for l,j in enumerate(order))for i in order))
   B.add(min(sig))
 return sorted(B)
def expand(a):
 j1=[i for i in range(4,7)if a[7]>>i&1];j0=next(i for i in range(4,7)if i not in j1);tar=j1+[j0,j0];b=list(a)+[0]*4
 for i,j in enumerate(tar,8):
  for k in (7,j):b[k]|=1<<i;b[i]|=1<<k
 for ff in it.combinations(range(8,12),2):
  f=[1]*4+[-1]*3+[0]+[int(i in ff)for i in range(8,12)];g=f[:8]+[1-i for i in f[8:]];k=[f[i]+(a[i]&15).bit_count()-(a[i]&112).bit_count()-(a[7]>>i&1)for i in range(7)]+[1,0,0,0,0]
  yield b,(f,g,k)
def model12(A,ax):
 R=range(len(A));pairs=list(it.combinations_with_replacement(R,2));rhs=[99-len(R)]+[14-A[i].bit_count()if i==j else 2-(A[i]>>j&1)-(A[i]&A[j]).bit_count()for i,j in pairs]; assert min(rhs)>=0
 ea={p:i+1 for i,p in enumerate(pairs)};off=[]
 for xx in ax:off+=[len(rhs)];rhs+= [9-xx.count(1),9-xx.count(-1)]+[-4*xx[i]-sum(xx[j]for j in R if A[i]>>j&1)for i in R]
 ps=list(it.combinations(range(3),2));off1=len(rhs);rhs+= [v-sum(ax[i][j]*ax[k][j]for j in R)for (i,k),v in zip(ps,[7,1,1])]
 r=[]
 for m in range(1<<len(R)):
  if (m&127).bit_count()>2 or any((m&A[i]).bit_count()+(m>>i&1)>2 for i in R):continue
  ii=[i for i in R if m>>i&1];base=[(0,1)]+[(ea[p],1)for p in it.combinations_with_replacement(ii,2)]
  if any(rhs[i]==0 for i,_ in base):continue
  for ff,gg in [(0,0),(-1,0),(0,-1),(1,0),(0,1)]:
   kk=2*(ff+gg)+(m&D).bit_count()-(m&H).bit_count()-(m>>7&1)
   if abs(kk)>1 or (m>>7&1 and (ff or gg)):continue
   xx=(ff,gg,kk)
   if any(v!=0 and ax[i][j]==v for i,v in enumerate(xx)for j in ii):continue
   if any(max(sum(ax[i][j]==w for j in ii)for w in (-1,1))>(4 if v else 3)for i,v in enumerate(xx)):continue
   c=list(base)
   for o,v in zip(off,xx):
    if v:c+=[(o+int(v<0),1)]+[(o+2+j,v)for j in ii]
   c += [(off1+j,xx[i]*xx[k])for j,(i,k)in enumerate(ps)if xx[i]*xx[k]]
   r.append(c)
 return r,rhs
def build(ci,dhz):
 d,h,z=dhz;B,_,X,*_=columns0(tuple(C[ci]));A=[m+(z>>i&1)*(1<<18)for i,m in enumerate(B)]+[z];op=511 if d&511 else 511<<9;fg=[2*(op>>i&1)-1 for i in range(18)]+[0];gg=[(d>>i&1)-(h>>i&1)for i in range(19)];kk=[2*f-gg[i]+(B[i]&d).bit_count()-(B[i]&h).bit_count()-(z>>i&1)for i,f in enumerate(fg[:18])]+[1]
 return A,[fg,gg,kk]
def cases(open19):
 obj=[]
 for ci,rows in enumerate(open19):
  for code in rows:
   if True:
    dhz=tuple(map(int,code.split('/')));A,axes=build(ci,dhz);d,h,z=dhz
    for pp in permutations(bits(d)):
     for nn in permutations(bits(h)):
      order=pp+nn+(18,);k=tuple(sum((A[i]>>j&1)<<s for s,j in enumerate(order))for i in order)
      if k!=(16,32,48,64,133,134,8,48):continue
      rem=tuple(i for i in range(18)if i not in order);names=order+rem
      AA=tuple(sum((A[i]>>j&1)<<s for s,j in enumerate(names))for i in names)
      signs=tuple(tuple(xx[i]for i in names)for xx in axes)
      obj.append((ci,code,order,AA,signs))
 return obj
def twoboards(open19):
 O=cases(open19);rr=[]
 for x,y in product(O,repeat=2):
  A,B=x[-2],y[-2];fA,gA,kA=x[-1];gB,fB,kB=y[-1]
  shift=lambda q:(q&255)|((q>>8)<<19)
  U=[(A[i]|shift(B[i]))if i<8 else A[i]for i in range(19)]+[shift(B[i])for i in range(8,19)]
  f=fA+(0,)*11;g=gA+gB[8:];k=kA+kB[8:]
  if any((U[i]&U[j]).bit_count()+(U[i]>>j&1)>2 for i,j in I.combinations(range(30),2)):continue
  if any(k[i] and k[i]==k[j] and U[i]>>j&1 for i,j in I.combinations(range(30),2)):continue
  if k.count(1)>9 or k.count(-1)>9:continue
  rr.append((x,y,U,f,g,k))
 return O,rr
def pools(U,f,g,k):
 Q=[i-j for i,j in zip(f,g)];C=[];E=[range(8,19),range(19,30)]
 for sh in range(2):
  R=E[sh];L=E[1-sh];ax=(f if sh else g)
  def ok(i,v):
   row=U[i]|v
   if sum( (row>>j&1)*ax[j]for j in range(30))!=0 or sum((row>>j&1)and ax[j]==1 for j in range(30))>3: return False
   if any((U[j]&row).bit_count()+(row>>j&1)>2 for j in list(range(8))+list(L)):return False
   if k[i] and any((row>>j&1)and k[j]==k[i]for j in range(30)):return False
   if sum((row>>j&1)and Q[j]==Q[i]for j in range(30))>1:return False
   return True
  for i in R:C.append([w<<L.start for w in range(1<<11)if ok(i,w<<L.start)])
 return C
def simple(U,f,g,k):
 b=pools(U,f,g,k);base=sum(map(len,b));changed=True
 while changed:
  t=[list(v)for v in b];changed=False
  for si in range(22):
   i=si+8;L=range(19,30)if i<19 else range(8,19)
   for j in range(8,30):
    if i==j:continue
    swap=j in L
    def accept(x,y):
     if swap and ((x>>j)^(y>>i))&1:return False
     return ((U[i]|x)&(U[j]|y)).bit_count()+((U[i]|x)>>j&1)<=2
    if t[si]:t[si]=[x for x in t[si]if any(accept(x,y)for y in b[j-8])]
   if len(b[si])!=len(t[si]):changed=True
  b=t
  if any(not v for v in b):return None,base,0
 return b,base,sum(map(len,b))
def collect(U,pools):
 out=[]
 def rec(dom):
  while 1:
   changed=False
   for i in range(22):
    j=i+8;R=(U[j]);tmp=dom[i]
    for h in range(22):
     if h==i:continue
     k=h+8;swap=(i<11)!=(h<11)
     q=dom[h];op=U[k];tmp=[x for x in tmp if any((not swap or ((x>>k)^(y>>j))&1==0)and ((R|x)&(op|y)).bit_count()+((R|x)>>k&1)<=2 for y in q)]
     if not tmp:return
    if len(tmp)!=len(dom[i]):changed=True;dom[i]=tmp
   if not changed:break
  m=min((len(q),i)for i,q in enumerate(dom)if len(q)>1)if any(len(q)>1 for q in dom)else None
  if m is None:out.append(tuple(U[:8])+tuple(U[i+8]|dom[i][0]for i in range(22)));return
  for x in dom[m[1]]:
   g=list(dom);g[m[1]]=[x];rec(g)
 rec(list(pools));return out
def labels(x):
 dh=tuple(map(int,x[1].split('/')));a,xx=build(x[0],dh);names=x[2]+tuple(i for i in range(18)if i not in x[2])
 A,cap,ms,*_=columns0(tuple(C[x[0]]));Q=[]
 for m in ms:
  for t in (0,1):
   y=m|t<<18;ii=[i for i in range(19)if y>>i&1]
   if any((y&a[i]).bit_count()+(y>>i&1)>2 for i in range(19)):continue
   if (m&(dh[0]|dh[1])).bit_count()>2:continue
   k=(m&dh[0]).bit_count()-(m&dh[1]).bit_count()-t
   if abs(k)>1 or k and any(xx[2][j]==k for j in ii):continue
   Q.append((sum((y>>j&1)<<i for i,j in enumerate(names)),k))
 return Q
def outer(x,y,A,f,g,k):
 u=labels(x);v=labels(y);d=defaultdict(list)
 for m,e in v:d[m%256,e].append(m)
 allm=[(m|((b>>8)<<19),e)for m,e in u for b in d[m%256,e]]
 R=range(30);pairs=list(cwr(R,2));rhs=[69]+[14-A[i].bit_count()if i==j else 2-(A[i]>>j&1)-(A[i]&A[j]).bit_count()for i,j in pairs];assert min(rhs)>=0
 ei={p:i+1 for i,p in enumerate(pairs)};off=len(rhs);rhs +=[9-k.count(1),9-k.count(-1)]+[-4*k[i]-sum(k[j]for j in R if A[i]>>j&1)for i in R];cols=[]
 for m,e in allm:
  if any((a&m).bit_count()+(m>>i&1)>2 for i,a in enumerate(A)):continue
  ii=[i for i in R if m>>i&1];c=[(0,1)]+[(ei[p],1)for p in cwr(ii,2)]
  if any(rhs[i]==0 for i,_ in c):continue
  if max(sum(k[j]==v for j in ii)for v in (-1,1))>(4 if e else 3):continue
  if e:c += [(off+int(e<0),1)]+[(off+2+i,e)for i in ii]
  cols.append(c)
 return cols,rhs
def canon(x):
 A=x[-2];fg,gg,k=x[-1];cd=defaultdict(list)
 for j in range(8,19):cd[fg[j],k[j],A[j]%256].append(j)
 best=None
 for cc in product(*(permutations(cd[key])for key in sorted(cd))):
  p=tuple(range(8))+sum(cc,());dist=tuple(sum(((A[i]>>j)&1)<<h for h,j in enumerate(p))for i in p);now=(dist,tuple(fg[j]for j in p),tuple(k[j]for j in p))
  if best is None or best>now:best=now
 return best
