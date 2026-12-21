import itertools as it
from itertools import combinations
import overlay as ov
P=tuple(range(3));N=(3,4,5);A=(6,7,8,9);B=(10,11,12,13);C=tuple(range(14,19));D=tuple(range(19,24))
tp=set(P+N+C+D);fp=set(P+N+A+B)
def mask(S):return sum(1<<j for j in S)
tm=mask(tp);fm=mask(fp);pm=mask(P+C);gm=mask(P+A)
def gens():
 for S in [[()]]+[[v for v in it.product(P+A,N+B)]]:
  for frow in S:
   fP=sum(k in P for k in frow);fN=sum(k in N for k in frow)
   for h in range(max(fP,fN),3):
    for c,d in it.product(combinations(C,h-fP),combinations(D,h-fN)):
     T=tuple(sorted(frow+c+d));yield T,mask(T),len(frow)//2,h
V=list(gens())

def make(Z):
 n=30; ps=list(it.combinations(range(n),2));pi={w:1+n+i for i,w in enumerate(ps)};cap=[];forbid=[0]*n;b=[99-n]+[14-z.bit_count()for z in Z]
 for i,j in ps:
  r=2-(Z[i]>>j&1)-(Z[i]&Z[j]).bit_count()
  if r<0:return ("old-pair",i,j),None
  if not r:forbid[i]|=1<<j;forbid[j]|=1<<i
  b.append(r)
 # New Fano-positive private points do not see new common positives, but every t-negative private does. Negative analogue.
 Pplus=tuple(i for i in ov.pp if Z[i]&(7<<27));Nminus=tuple(i for i in ov.nn if Z[i]&(7<<24))
 assert len(Pplus)==len(Nminus)==4
 def colsets(v,z,m):
  cp=(tuple(range(z,z+3)),tuple(range(z+3,z+6)))
  return (cp[0]+v[0],cp[1]+v[1]),(cp[0]+tuple(i for i in ov.nn if i not in v[1]),cp[1]+tuple(i for i in ov.pp if i not in v[0]))
 F1,T1=colsets((ov.pp[:4],ov.nn[:4]),0,0);F2,T2=colsets((Pplus,Nminus),24,0)
 M=[];oldW=[];oldH=[];iw=[];ih=[];iwc=[];ihc=[]
 for F,T in [(F1,T1),(F2,T2)]:
  pp,nn,Fp,Fn=map(mask,(F[0],F[1],T[0],T[1]));M.append((pp,nn,Fp,Fn));fo=pp|nn;to=Fp|Fn
  W=[i for i in range(n)if not(fo>>i&1)and not(Z[i]&fo)];H=[i for i in range(n)if not(to>>i&1)and (Z[i]&Fp).bit_count()==2];w=mask(W);h=mask(H);oldW.append(w);oldH.append(h)
  if any(Z[i]&w for i in W):return ("W-edge",),None
  if any(Z[i]&h for i in H):return ("H2-edge",),None
  iw.append(len(b));b.extend(3*int(not(fo>>i&1)and i not in W)-(Z[i]&w).bit_count()for i in range(n));ih0={}
  for i in range(n):
   if to>>i&1:ih0[i]=len(b);b.append(2-(Z[i]&h).bit_count())
  ih.append(ih0);iwc.append(len(b));b.append(15-len(W));ihc.append(len(b));b.append(8-len(H))
 if min(b)<0:return ("negative-marginal",b.index(min(b))),None
 columns=[]
 for init,m,ff,tt in V:
  if any(forbid[i]&m for i in init):continue
  fp,fn,tp,tn=M[1];ap=(m&fp).bit_count();an=(m&fn).bit_count();dk=(m&tp).bit_count()-ap
  if max(ap,an)>1:continue
  for f in range(max(ap,an),2):
   for s,t in it.product(it.combinations(range(24,27),f-ap),it.combinations(range(27,30),f-an)):
    u=init+s+t;g=m+mask(s+t)
    if any(forbid[i]&g for i in s+t)or any((z&g).bit_count()+(g>>i&1)>2 for i,z in enumerate(Z)):continue
    h=(g&tp).bit_count()
    if h>2 or (g&tn).bit_count()!=h:continue
    if any((p==0 and g&w)or(k==2 and g&d)for p,k,w,d in zip((ff,f),(tt,h),oldW,oldH)):continue
    rs=[0]+[i+1 for i in u]+[pi[i,j]for i,j in it.combinations(u,2)]
    for j,(p,k) in enumerate(((ff,tt),(f,h))):
     if p==0:rs.extend([iwc[j],*[iw[j]+i for i in u]])
     if k==2:rs.extend([ihc[j],*[ih[j][i]for i in u if i in ih[j]]])
    if any(b[i]==0 for i in rs):continue
    columns.append(rs)
 return b,columns
