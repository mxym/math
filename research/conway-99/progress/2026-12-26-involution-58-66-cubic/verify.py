from math import comb
from collections import Counter

def balanced(k,degree_sum,par):
 if not k:return 0 if not degree_sum else 10**7
 if degree_sum<par*k or degree_sum>k*(12+par) or (degree_sum-par*k)%2:return 10**7
 q,b=divmod((degree_sum-par*k)//2,k)
 return (k-b)*(par+2*q)**2+b*(par+2*q+2)**2

from functools import cache
@cache
def adj(n,k):
 out=[]
 # 29 disjoint paired adjacent orbits; their quotient degree is no more than 13.
 s1=20*n;c=Counter();loose=[]
 for m in range(13*n//2+1):
  c['m']+=1;s2=4*n*n+396*n+90*m
  if s1*s1>k*s2 or s2>63*s1:continue
  c['m2']+=1
  # 14 eigenvalues in [0,63], with zeros appended; Cauchy for the weights 63-lambda.
  s3cap=63*s2-( (63*s1-s2)**2+63*k-s1-1)//(63*k-s1)
  q,b=divmod(2*m,n);sdeg_min=(n-b)*q*q+b*(q+1)**2
  for t in range(m//3+1):
   c['triangle']+=1
   def s3(sd):return 7776*n+54*(90*m+4*n*n)+486*sd-216*n*m+8*n**3-4374*t
   if s3(sdeg_min)>s3cap:continue
   c['beforepar']+=1;loose.append((m,t))
   mx=min(n,2*(m-3*t))
   mind=min(balanced(o,s,1)+balanced(n-o,2*m-s,0) for o in range(0,mx+1,2) for s in range(o,13*o+1,2))
   if s3(mind)>s3cap:continue
   c['survivors']+=1;out.append((m,t))
 pass
 return out

from math import comb
from collections import Counter
def extcase(N,rank=14):
 n=99-N;em=n*(27+n)//18;rows=[];H=Counter()
 for c in range(N//2+1):
  F=N-2*c
  for a in range(min((28 if rank==14 else 33),c)+1):
   xx=28*N-27*c-9*a;maxcost=2*rank*63*xx-2*xx*xx
   if xx>rank*63 or maxcost<0:continue
   for e in range(em+1):
    max_t=(maxcost//rank-2*n*N-45*(14*n-2*e))//81
    if max_t<0:continue
    for t in range(0,min(max_t,14*F,14*n-2*e)+1,2):
     for ef in range(min(F*(F-1)//2,(14*F-t)//2)+1):
      fc=(14*F-t-2*ef)//2
      for b in range((c-a)//2+1):
       cs=2*c-a-fc-4*b
       if cs<0 or cs>(max_t-t)//2:continue
       # bounds on how many fixed-neighbor incidences can be placed on each swap.
       if fc>a+2*(c-a-2*b):continue
       # trace fixed pair common capacity (very loose negative)
       if F*(F-1)-ef>2*(c-a-2*b)+ef*max(0,F-2)+t*max(0,F-1)//2:continue
       rows.append((c,a,e,F,t,ef,b,cs))
 print(N,len(rows),Counter((c,a)for c,a,*_ in rows))
 return rows


def sq(n,s):
 q,b=divmod(s,n);return (n-b)*q*q+b*(q+1)**2
def third(R,N,k=14):
 n=99-N;keep=[]
 for c,a,e,F,t,ef,b,cs in R:
  eo=693-14*n+e; X=28*N-27*c-9*a;D=2*n*N+45*(14*n-2*e)+81*t+162*cs
  S2=63*X-D//2
  trFA2=12*F-2*a+2*N-t-2*cs
  if (2*eo+trFA2)%2:continue
  trL2=eo+trFA2//2
  sw=(14*n-2*e-t)//2
  if not c-a or not a:ddlist=[0]if not a else [sw]
  else:ddlist=range(max(0,sw-14*(c-a)),min(13*a,sw)+1)
  if not ddlist:continue
  def B(n,tot):return sq(n,tot)-22*tot+121*n if n else 0
  best=min(243*(B(F,t)+2*B(a,dd)+2*B(c-a,sw-dd))+729*dd for dd in ddlist)
  cc=0 # each vertical matched adjacent orbit contributes its entering incidences to the trace leakage
  trFA3=24*a-trFA2+4*eo-cc
  T_Omax=231-7*n+e-max(0,(2*e-7*n+2)//3)
  trL3max=(6*T_Omax+trFA3)//2
  J2=sq(N,2*eo)-12*eo+9*N
  S3=729*(27*(N-c)-27*a+9*trL2-trL3max)+best+27*N*(3*N-2*eo)+N**3
  gap=(63*k-X)*(63*S2-S3)-(63*X-S2)**2
  if gap>=0:keep.append((c,a,e,F,t,ef,b,cs,gap))
 print('cubic',N,len(keep),flush=True)
 return keep

def cross(N,k,cut):
 R=third(extcase(N,k),N,k)
 n=99-N;ok=[]
 for c,a,e,F,t,ef,b,cs,gap in R:
  if a>cut:continue
  L=N-2*a;q=c-a;eo=693-14*n+e
  mint=max(0,(2*e-7*n+2)//3)
  # To <=231-7n+e-mint, >=0.
  maxT=231-7*n+e-mint;mintO=max(0,2*eo-7*N+2)//3
  # All non-AA swapped pairs have no internal edge except K2,2 etc. Bound rem-rem, rem--S.
  elo=ef+4*b; ehi=ef+4*b+2*(q*(q-1)//2-b)+2*q*F # unpaired orbits can only match, no fourth edge after K2,2 counted
  slo=max(t,14*n-2*e-26*a);shi=min(t+28*q,14*n-2*e)
  # Nonadjacent swapped pairs in K2,2 spend two neighbors per endpoint outside S
  shi=min(shi,t+28*q-8*b)
  mlo=eo-a-14*L+slo+elo; mhi=eo-a-14*L+shi+ehi
  good=[(m,j)for m,j in adj(a,k)if mlo<=2*m<=mhi and mintO-7*L<=2*j<=maxT]
  if good:ok.append((c,a,e,F,t,ef,b,cs,good))
 print('paired-subgraph',N,len(ok),flush=True);return ok
def triples(R,N,k):
 n=99-N;rows=[]
 for c,a,e,F,t,ef,b,cs,G in R:
  eo=693-14*n+e;q=c-a;X=28*N-27*c-9*a;D=2*n*N+45*(14*n-2*e)+81*t+162*cs;S2=63*X-D//2
  trL2=eo+(12*F-2*a+2*N-t-2*cs)//2
  sw=(14*n-2*e-t)//2
  mxT=231-7*n+e-max(0,(2*e-7*n+2)//3)
  def B(s,h):return sq(s,h)-22*h+121*s if s else 0
  v=[]
  for da in range(max(0,sw-14*q+4*b),min(13*a,sw)+1):
   J2=B(F,t)+2*B(a,da)+2*B(q,sw-da)
   l3=40*a-3*da+3*mxT+3*(ef//3)+12*comb(q,2)
   S3=729*(27*(N-c)-27*a+9*trL2-l3)+243*J2+27*N*(3*N-2*eo)+N**3
   if (63*k-X)*(63*S2-S3)>=(63*X-S2)**2:v.append(da)
  if v:rows.append((c,a,e,F,t,ef,b,cs,v))
 print('twisted',N,len(rows),flush=True);return rows
def adjall(R,N,k):
 n=99-N;rows=[]
 for c,a,e,F,t,ef,b,cs,G in R:
  if c!=a:rows.append((c,a,e,F,t,ef,b,cs,G));continue
  eo=693-14*n+e;fc=(14*F-t-2*ef)//2
  m2=eo-a-2*fc-ef
  if m2%2:continue
  m=m2//2;mxT=231-7*n+e-max(0,(2*e-7*n+2)//3)
  loT=0
  X=28*N-27*c-9*a;D=2*n*N+45*(14*n-2*e)+81*t+162*cs;S2=63*X-D//2
  trL2=eo+(12*F-2*a+2*N-t-2*cs)//2
  sw=(14*n-2*e-t)//2
  def B(s,h):return sq(s,h)-22*h+121*s if s else 0
  J2=B(F,t)+2*B(c,sw)
  survivors=[]
  for m1,H in G:
   if m1!=m:continue
   for TF in range(ef//3+1):
    to=2*H+fc+TF;ts=231-7*n+e-to
    if not loT<=to<=mxT:continue
    l3=a+6*m+6*fc+6*H+6*TF
    # Parity after deleting the pairwise edge-disjoint H triangles.
    V=2*m+fc;oddmax=2*(m-3*H)
    best=min(balanced(o,z,1)+balanced(a-o,V-z,0) for o in range(V%2,a+1,2) if abs(o-fc)<=oddmax for z in range(o,min(13*o,V)+1,2)) if any(abs(o-fc)<=oddmax for o in range(V%2,a+1,2)) else 10**7
    if best>1000000:continue
    J2=max(B(F,t)+2*B(c,sw),B(F,t)+2*(best-4*V+4*a))
    S3=729*(27*(N-c)-27*a+9*trL2-l3)+243*J2+27*N*(3*N-2*eo)+N**3
    if (63*k-X)*(63*S2-S3)<(63*X-S2)**2:continue
    survivors.append((m1,H,TF))
  if survivors:rows.append((c,a,e,F,t,ef,b,cs,survivors))
 print('exact paired',N,len(rows),flush=True);return rows

for N,k,cap in [(58,14,28),(59,14,28),(66,15,33),(67,15,33)]:
 R=cross(N,k,cap);V=triples(R,N,k);S={tuple(r[:8])for r in V};F=adjall([r for r in R if tuple(r[:8])in S],N,k);print('ENDPOINT',N,k,len(R),len(V),len(F),flush=True);assert not F
