"""Exact integer replay: three excluded zero-residual exterior words on one #396 lift.
Python 3.10+, NumPy; no optimizer or network; needs companion primal.txt. Numbering is zero-based.
Certificates include one exact fractional positive control before the rank condition.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from functools import reduce
from collections import Counter
def lcm(a,b):return a*b//gcd(a,b)
def bits(w):
 while w:
  b=w&-w;yield b.bit_length()-1;w-=b
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def intmat(adj,scale,diag,unit):
 return [[diag*(i==j)+scale*(adj[i]>>j&1)+unit for j in range(len(adj))] for i in range(len(adj))]
def inv(A):
 n=len(A);t=[[F(v) for v in row]+[F(j==i) for j in range(n)] for i,row in enumerate(A)]
 for i in range(n):
  j=next(j for j in range(i,n) if t[j][i]);t[j],t[i]=t[i],t[j]
  h=t[i][i];t[i]=[a/h for a in t[i]]; r=t[i]
  for j in range(n):
   if j!=i and t[j][i]:
    v=t[j][i];t[j]=[x-v*y for x,y in zip(t[j],r)]
 den=reduce(lcm,(a.denominator for r in t for a in r[n:]),1)
 return den,[[int(a*den) for a in r[n:]] for r in t]
def posdef(A):
 A=[r.copy() for r in A];p=1
 for i in range(len(A)):
  z=A[i][i]
  if z<=0:return False
  for j in range(i+1,len(A)):
   for k in range(j,len(A)):
    a=z*A[j][k]-A[j][i]*A[i][k];assert a%p==0
    A[j][k]=A[k][j]=a//p
  p=z
 return True
def p7(A):
 t=[[x%7 for x in r] for r in A];p=[];d=1;n=len(A)
 for j in range(len(t[0])):
  k=len(p);rs=[i for i in range(k,n) if t[i][j]]
  if not rs:continue
  i=rs[0];t[i],t[k]=t[k],t[i];d=d*(1 if i==k else -1)*t[k][j]%7
  z=pow(t[k][j],-1,7);t[k]=[a*z%7 for a in t[k]]
  for i in range(n):
   if i!=k and t[i][j]:z=t[i][j];t[i]=[(a-z*b)%7 for a,b in zip(t[i],t[k])]
  p.append(j)
  if len(p)==n:break
 return p,d,t
def submatrix(A,p):return [[A[i][j] for j in p] for i in p]
def gramrank(A):
 p,_,_=p7(A);_,disc,_=p7(submatrix(A,p));return len(p),disc
def form(A):
 # Removing the three closed centers works over the rationals, not
 # necessarily mod seven. Verify all three are in the span explicitly.
 n=len(A);p=list(range(3,n));sub=submatrix(A,p);assert posdef(sub)
 den,J=inv(sub)
 def proj(u):
  up=[u[i] for i in p];r=[dot(row,up) for row in J]
  if any(dot([A[i][j] for j in p],r)!=den*u[i] for i in range(3)):return None
  return up,r
 for i in range(n):assert proj(A[i]) is not None
 return den,proj
def dots(v,n):return [(v>>i)&1 for i in range(n)]
def budgets(adj):
 n=len(adj)
 return [[(14 if i==j else 2)-(adj[i]>>j&1)-(adj[i]&adj[j]).bit_count() for j in range(n)] for i in range(n)]
def eligible(adj):
 n=len(adj);return all(not(adj[i]>>i&1) and all((adj[i]>>j&1)==(adj[j]>>i&1) for j in range(i)) for i in range(n)) and min(min(r) for r in budgets(adj))>=0
def augment(adj,vs,es):
 n=len(adj);t=adj.copy()+list(vs)
 for j,v in enumerate(vs):
  for i in bits(v):t[i]|=1<<(n+j)
 for (i,j),e in zip(combinations(range(len(vs)),2),es):
  if e:t[n+i]|=1<<(n+j);t[n+j]|=1<<(n+i)
 return t


import numpy as np,sys,time
from functools import lru_cache
def psd_profile(t):
 # Fraction-free symmetric Schur elimination; a zero diagonal of a PSD
 # remainder forces a zero row. Every negative and such nonzero row is a NO.
 A=[r.copy() for r in t];piv=[];den=1;n=len(A)
 for i in range(n):
  h=A[i][i]
  if h<0:return None
  if h==0:
   if any(A[i][j] for j in range(i+1,n)):return None
   continue
  piv.append(i)
  for j in range(i+1,n):
   for l in range(j,n):
    z=h*A[j][l]-A[j][i]*A[i][l];assert z%den==0
    A[j][l]=A[l][j]=z//den
  den=h
 return piv

from itertools import permutations
def cshape(m): # canonical axis table row-pair tuple
 vals=[]
 for p in permutations(range(6)):
  a=[None]*6
  for i,w in enumerate(m):a[p[i]]=tuple(sorted(p[j] for j in w))
  vals.append(tuple(a))
 return min(vals)
def candidate_shapes():
 shapes=set()
 for a,b in combinations(range(6),2):
  for p in permutations(range(6)):
   tab=[(v,v) for v in p];tab[a]=tab[b]=tuple(sorted((p[a],p[b])))
   if any(i in row for i,row in enumerate(tab)):continue
   flow=[sum(int(not(m>>j&1)) for i,rr in enumerate(tab) if m>>i&1 for j in rr) for m in range(1,63)]
   if min(flow)>=2:shapes.add(tuple(tab))
 orbits=set(cshape(m) for m in shapes)
 return sorted(orbits)
def lift(M):
 # Each split row chooses which target axis gets its bit 0; doubled rows
 # fix the order at source; each destination independently assigns its two
 # incoming source endpoints to indices 2j and 2j+1.
 split=[i for i,w in enumerate(M) if w[0]!=w[1]]
 for bits0 in product(range(2),repeat=len(split)):
  rr=[list(q) for q in M]
  for i,f in zip(split,bits0):
   if f:rr[i]=rr[i][::-1]
  inc=[[] for j in range(6)]
  for i,w in enumerate(rr):
   for j,z in enumerate(w):inc[z].append(2*i+j)
  assert all(len(q)==2 for q in inc)
  for twist in product(range(2),repeat=6):
   p=[0]*12
   for j in range(6):
    for b,t in enumerate(inc[j]):p[t]=2*j+(b^twist[j])
   yield tuple(p)
def symorbs(M):
 aut=[]
 for p in permutations(range(6)):
  if any(tuple(sorted(p[t] for t in w))!=tuple(M[p[i]]) for i,w in enumerate(M)):continue
  for b in product(range(2),repeat=6):aut.append(tuple(2*p[i//2]+((i%2)^b[i//2]) for i in range(12)))
 allp=set(lift(M));orbs=[]
 while allp:
  p=min(allp);o=set()
  for f in aut:
   a=list(range(12))
   for i in range(12):a[f[i]]=f[p[i]]
   o.add(tuple(a))
  assert o<=allp;allp-=o;orbs.append((p,len(o)))
 return orbs
def triH(pi):
 A=[0]*39
 def edge(a,b):
  assert a!=b and not(A[a]>>b&1);A[a]|=1<<b;A[b]|=1<<a
 for a,b in combinations(range(3),2):edge(a,b)
 for q in range(3):
  for i in range(12):
   edge(q,3+12*q+i)
   if i%2==0:edge(3+12*q+i,4+12*q+i)
 for i in range(12):edge(3+i,15+i);edge(15+i,27+i);edge(27+i,3+pi[i])
 return A
def survey():
 M=candidate_shapes();print('shapes-four-doubled',len(M),flush=True)
 for k,t in enumerate(M):
  os=symorbs(t);rr=Counter();ex=[]
  for pi,m in os:
   a=triH(pi);assert eligible(a)
   r,d=gramrank(intmat(a,-1,3,4));rr[r,d in (1,2,4)]+=m
   ex.append((pi,m,r,d))
  print('shape',k,t,'orbits',len(os), 'rank/tab',list(rr.items()),'representatives',ex,flush=True)

M396=((1,2),(3,4),(3,4),(0,5),(0,5),(1,2))
def survey396():
 M=M396;assert min(sum(not(mask>>j&1) for i,p in enumerate(M) if mask>>i&1 for j in p) for mask in range(1,63))>=2
 os=symorbs(M)
 for n,(p,m) in enumerate(os):
  a=triH(p);assert eligible(a);r,d=gramrank(intmat(a,-1,3,4))
  print('396',n,p,'size',m,'rank',r,'disc',d,flush=True)

def matrix(a):return np.array([dots(v,len(a)) for v in a],np.int16)

def fastbank(pi):
 A=triH(pi);n=39;H=matrix(A);I=np.eye(n,dtype=np.int64);K=12*I+2-H-H@H;assert np.min(K)>=0
 pairs=[[v for v in combinations(range(3+12*j,15+12*j),2) if (v[0]-3)//2!=(v[1]-3)//2] for j in range(3)]
 ops=[]
 for s,d,u in [(-9,27,1),(11,44,-2)]:
  T=intmat(A,s,d,u);p=psd_profile(T);assert len(p)==36
  p=np.array(p);op=np.array([i for i in range(n) if i not in p]);D,J=inv(submatrix(T,p));J0=np.zeros((39,39),dtype=object);J0[np.ix_(p,p)]=np.array(J,dtype=object)
  # diagonal gap polynomial alpha + sum linear[p] + sum two[p,q]
  one=J0.sum(1);alpha=(d+u)*D-u*u*one.sum();lf=-2*u*s*one-s*s*J0.diagonal();sq=-2*s*s*J0
  # omitted-column consistency: a mass plus six row contributions
  T=np.array(T,dtype=object);Z=J0@T[:,op]
  ox=u*(Z.sum(0)-D); oz=s*(Z-D*np.eye(n,dtype=int)[:,op])
  ops.append((alpha,lf,sq,ox,oz,u,s,D,J0))
 vals=[];wc=[];qs=[]
 for pair in pairs[0]:
  ix=np.array([pair+b+c for b in pairs[1] for c in pairs[2]],dtype=int)
  ok=np.ones(len(ix),dtype=bool)
  for i,j in combinations(range(6),2):ok &= K[ix[:,i],ix[:,j]]>0
  ix=ix[ok]; v=np.zeros((len(ix),39),np.int16);v[np.arange(len(ix))[:,None],ix]=1;ix=ix[(v@(H+I)<=2).all(1)]
  q=[]
  for a,f,ss,ox,oz,*_ in ops:
   norm=a+f[ix].sum(1)
   for i,j in combinations(range(6),2):norm+=ss[ix[:,i],ix[:,j]]
   mask=(norm>=0)&(oz[ix].sum(1)+ox==0).all(1)
   ix=ix[mask];q=[z[mask] for z in q]+[norm[mask]]
  vals.extend(ix.tolist());qs.extend(zip(*[r.tolist() for r in q]))
 W=np.array(vals,dtype=np.int64);V=np.zeros((len(W),39),dtype=np.int16);V[np.arange(len(W))[:,None],W]=1
 M=intmat(A,-1,3,4);P,_,_=p7(M);r=len(P);dsc=gramrank(M)[1];M0=submatrix(M,P);_,_,uu=p7([r0+[int(i==j) for j in range(r)] for i,r0 in enumerate(M0)])
 J=np.array([u[r:] for u in uu],dtype=np.int16);U=4-V[:,P];Y=U@J%7;nr=(-np.sum(Y*U,axis=1))%7
 return A,H,W,V,np.array(qs,dtype=object),ops,pairs,U,Y,nr,dsc
def conditional(bank,x,px=None):
 A,H,W,V,Q2,ops,pairs,U,Y,nr,dsc=bank;n=len(W)
 # The fixed exterior x has a prescribed contact pair per bank, hence
 # exactly eight far neighbors, after its six already specified old neighbors.
 want=2-V[x]-V[x]@H;assert (want>=0).all() and sum(want)==48
 hits=V@V[x];satY=(V@(H+np.eye(39,dtype=np.int16))>=2)[:,W[x]].any(1)
 ok=(hits<=1)&((V[:,want==0].sum(1))==0)&(~satY)
 idx=np.where(ok)[0]
 # In either exact real projection the Schur Gram on {x,y} must be PSD.
 for k,(_,lf,sq,_,_,unit,scale,dd,J0) in enumerate(ops):
  C=(unit+scale*V[x]).astype(object)@J0
  off=(unit+scale)*dd-unit*C.sum()-scale*C[W[idx]].sum(1)
  idx=idx[off*off<=Q2[x,k]*Q2[idx,k]]
 eps=1 if dsc in (1,2,4) else 3
 norm=lambda xy:(xy[0]*xy[0]+eps*xy[1]*xy[1])%7
 allxy=list(product(range(7),repeat=2));possible=[a for a in allxy if norm(a)==nr[x]]
 if px is None:px=possible[0]
 rr=(3-Y[idx]@U[x])%7; match={}
 for a,b in allxy:match.setdefault((norm((a,b)),(px[0]*a+eps*px[1]*b)%7),[]).append((a,b))
 ss=[];point=[]
 for z,y in enumerate(idx):
  for yy in match.get((nr[y],rr[z]),[]):ss.append(y);point.append(yy)
 return np.array(ss,dtype=np.int32),np.array(point,dtype=np.int16),want,px
def samplebank(uid):
 pi,sz=symorbs(M396)[uid];bank=fastbank(pi);A,H,W,V,Q,ops,pairs,U,Y,nr,d=bank;N=len(W)
 # all complete wing-pair masks are mandatory at multiplicity one.
 hist=Counter(tuple(w[2*b:2*b+2]) for w in W for b in range(3));q=min(hist,key=hist.get);hit=np.where(V[:,q[0]]*V[:,q[1]])[0]
 print('BANK',uid,N,'minport',q,hist[q],flush=True)
 for x in hit[np.linspace(0,len(hit)-1,12,dtype=int)]:
  s,p,b,px=conditional(bank,x);print('ONEFAR',uid,int(x),'word',W[x].tolist(),'norm',int(nr[x]),px,'neighbors',len(set(s)),len(s),'tiny',min(np.count_nonzero(V[s,j]) for j in np.where(b>0)[0]) if len(s) else 0,flush=True)


def graph_sym(pi):
 n=12;P=tuple(pi);Q=tuple(range(12));inv=tuple(P.index(i) for i in Q)
 touch={(0,1):Q,(1,0):Q,(1,2):Q,(2,1):Q,(2,0):P,(0,2):inv}
 for a in permutations(range(3)):
  t01,t12,t20=[touch[a[j],a[(j+1)%3]] for j in range(3)]
  for p in permutations(range(6)):
   for e in product(range(2),repeat=6):
    f=tuple(2*p[i//2]+((i&1)^e[i//2]) for i in Q);g=tuple(t01[i] for i in f);h=tuple(t12[i] for i in g)
    if any((g[i]^1)!=g[i^1] or (h[i]^1)!=h[i^1] or t20[h[i]]!=f[P[i]] for i in Q):continue
    yield tuple(a)+tuple(3+12*a[j]+i for j,T in enumerate([f,g,h]) for i in T)
def orbits0(pi,W,nr):
 syms=list(graph_sym(pi));print('Old39 sym',len(syms),flush=True);nums={tuple(map(int,w)):j for j,w in enumerate(W) if nr[j]==0};todo=set(nums.values());cs=[]
 while todo:
  x=min(todo);o={nums[tuple(sorted(f[t] for t in W[x]))] for f in syms}
  assert o<=todo;todo-=o;cs.append((x,len(o)))
 print('zeroorbits',len(cs),Counter(v for x,v in cs),flush=True);return cs

import base64,zlib,json
CERTS={"6":[24,-8606020,[1000003,1000003,1000003,659322,1000003,911827,659322,1000003,1000003,659322,911827,1000000,1000000,-1000000,-320641,-55778,-1000000,0,-436373,-726453,-980461,1000000,477455,38076,1000000,-1000000,-396293,-252505,1000000,-982966,-1000000,-996326,-152639,-1000000,683868,82167,170344,1000003,170344,82167,1000003,-999997,-999997,1000003,82167,1000000,388611,897796,0,264863,490982,320641,-115731,-405812,510521,-916834,-372244,-125752,-334168,-165832,-44088,-416333,-334168,333166,-165832,319806,-316466,-647796,-1000000,1000003,82167,-288574,-376751,82167,-999997,-999997,82167,-376751,1000000,190715,401136,1000000,190715,-42084,246493,-189880,-479960,-22545,-279559,12525,0,250501,1000000,81663,-290581,250501,0,-269539,-13360,-190715,-522044,-333166,170344,-200398,-288574,170344,-911821,-911821,170344,-288574,506012,228290,1000000,-36573,228290,-4509,284068,-152305,-442385,15030,-241984,50100,-81663,168838,-351202,0,-372244,168838,-81663,-351202,-95023,-272378,-603707,-414830,1000003,82167,1000003,-999997,-999997,1000003,82167,501,305444,814629,-83166,181697,1000000,237475,-198898,-488978,427355,-1000000,-455411,-42585,-251002,-82665,39078,-333166,-251002,416333,-82665,402973,-233300,-564629,-916834,-288574,170344,-911821,-911821,170344,-288574,455912,178190,388611,-86673,1000000,-54609,233968,-202405,-492485,-35070,-292084,0,-31563,218938,-301102,50100,-322144,218938,-31563,-301102,-44923,-222278,-553607,-364729,1000003,-999997,-999997,82167,-376751,277722,0,210421,-264863,0,-232799,55778,1000000,-670675,-213260,-470274,-178190,190715,441216,-78824,272378,-99866,441216,190715,-78824,177355,0,-331329,-142452,-999997,-999997,1000003,82167,83667,388611,897796,0,264863,490982,1000000,-115731,-405812,510521,-916834,-372244,-125752,-334168,-165832,-44088,-416333,-334168,333166,-165832,319806,-316466,-647796,-1000000,1000003,-999997,-999997,1000000,139613,51269,-1503,263360,-428357,319138,-117234,-407315,1000000,504509,544088,290581,1000000,-208417,372244,0,1000000,-168337,-208417,-181697,99866,-231463,498497,-999997,-999997,1000000,139613,51269,-1503,263360,-428357,319138,-117234,1000000,-408818,504509,544088,290581,1000000,-208417,372244,0,1000000,-168337,-208417,-181697,99866,-231463,498497,1000003,501,305444,814629,-83166,181697,407816,237475,-198898,-488978,427355,-1000000,1000000,-42585,-251002,-82665,39078,-333166,-251002,416333,-82665,402973,-233300,-564629,-916834,277722,0,210421,-264863,0,-232799,55778,-380595,-670675,-213260,1000000,-178190,190715,441216,-78824,272378,-99866,441216,190715,-78824,177355,0,-331329,-142452,1000000,-1000000,-911824,1000000,-1000000,-911824,-1000000,-911824,-1000000,1000000,-252505,-366733,1000000,-126754,-541082,-76152,163828,-333166,-126754,-319806,-176019,62625,1000000,-407983,-494489,-628424,0,-494489,-582665,-494489,0,1000000,-417836,1000000,279225,359886,-178190,621910,279225,277221,359886,290581,522044,425518,-389613,1000000,0,927188,133935,45758,133935,927188,-313961,-88176,-649132,-1000000,1000000,1000000,-358550,-1000000,986640,1000000,1000000,-458417,996326,-680194,-334335,170341,-200401,-288577,-200401,170341,1000000,0,-231463,-159820,1000000,-405812,59118,-159820,261022,237976,274382,-40748,197896,594188,1000000,-334335,-422512,-334335,36406,866065,-133935,-429359,-357715,40080,-603707,-138778,1000000,63126,40080,76486,-238644,0,396293,170341,82164,170341,1000000,659319,-88176,-271042,-658317,427856,-445391,1000000,-658317,680361,427856,693721,-80327,158317,13527,1000000,-200401,170341,1000000,0,-552104,-480461,-82665,-726453,-261523,-480461,-59619,1000000,-46259,-361389,-122745,273547,-288577,82164,911824,-88176,-71643,0,397796,-245992,218938,0,1000000,397796,434202,119071,357715,754008,1000000,1000000,0,174349,245992,643788,0,464930,245992,666834,643788,680194,1000000,603707,1000000,659319,-88176,-290581,-677856,408317,-464930,0,-677856,660822,408317,1000000,-99866,138778,-6012,1000000,216934,1000000,-1000000,-14529,507515,1000000,-1000000,-1000000,-986640,407649,589178,1000000,-366733,163828,-126754,-541082,-76152,163828,-333166,-126754,-319806,-176019,1000000,1000000,1000000,-229459,-458918,113226,-427856,0,-229459,0,113226,-458918,1000000,-1000000,-1000000,-427856,-510020,-1000000,-1000000,-1000000,-427856,-1000000,1000000,1000000,-229459,-1000000,1000000,1000000,1000000,-229459,1000000,0,-458918,-1000000,1000000,1000000,1000000,-458918,1000000,1000000,1000000,0,-229459,0,113226,-458918,1000000,-1000000,-1000000,-1000000,-427856,-1000000,1000000,1000000,1000000,0,1000000,-1000000,1000000,-229459,1000000,0,1000000,1000000,-1000000,-458918,1000000,1000000,1000000,458918,0,0,458918,0,0,458918,-458918,-458918,458918,0,1000000,582665,1000000,458918,458918,917836,458918,458918,458918,917836,-252505,0,1000000,-739980,-51603,-281062,-281062,-739980,177856,-51603,177856,-281062,-281062,-822144]],"10":[24,-995306,[1000004,1000004,853337,1000004,-15552,-182218,373337,4,-182218,-655552,-531107,1000000,1000000,84444,-596667,636667,207778,-607778,-616667,-293333,-74444,-884444,-1000000,1000000,296667,201111,285556,201111,58889,225556,-240000,58889,1000000,-293333,-594444,-104440,853337,1000004,944448,-679996,4,-373329,-679996,180004,180004,1000000,514444,-50000,-855556,1000000,322222,-866667,-1000000,-303333,-333333,-183333,-174444,818889,-133333,-477778,-144444,-477778,713333,-328889,165556,713333,1000000,361111,-188889,1000004,175560,-128885,-437774,-24440,-397774,-437774,-626663,-359996,1000000,395556,115556,1000000,98889,-45556,-434444,-301111,-404444,98889,0,-257778,456667,37778,226667,26667,226667,368889,108889,354444,368889,371111,16667,0,1000004,820004,-146663,400004,26671,-146663,188893,322226,287778,105556,1000000,-988889,200000,-211111,-1000000,-1000000,-703333,-466667,-441111,-565556,747778,62222,-15556,51111,-15556,651111,0,370000,651111,795556,298889,15556,1000004,4,546671,173337,4,335560,468893,287778,105556,-316667,-988889,200000,1000000,-1000000,-1000000,-703333,-466667,-441111,-565556,674444,-11111,-88889,-22222,-88889,577778,-73333,296667,577778,722222,225556,-57778,-677774,-6663,-379996,-677774,991115,1000004,431111,0,288889,-507778,1000000,643333,-518889,-643333,26667,14444,1000000,1000000,261111,-673333,-1000000,-684444,-1000000,1000000,-860000,470000,1000000,433333,647778,115556,1000004,626671,986671,-775552,-108885,-414444,470000,616667,477778,-1000000,-344444,466667,1000000,-303333,1000000,527778,-130000,-370000,11111,1000000,0,1000000,-431111,482222,354444,-431111,-855556,-783333,0,773337,1000004,-237774,295560,0,617778,622222,350000,-461111,-72222,1000000,738889,-164444,872222,524444,0,-577778,-463333,258889,-474444,258889,-647778,-125556,-128889,-647778,-930000,-1000000,-483333,1000004,-611107,-77774,-461111,156667,161111,-111111,-922222,-533333,-122222,277778,-625556,1000000,63333,-461111,70000,184444,906667,173333,906667,0,522222,518889,0,-282222,-352222,164444,-775552,-108885,-414444,470000,616667,477778,-1000000,-344444,466667,1000000,1000000,1000000,527778,-130000,-370000,11111,1000000,0,1000000,-431111,482222,354444,-431111,-855556,-783333,0,1000004,13333,-151111,280000,-383333,761111,367778,-394444,-385556,-115556,138889,1000000,1000000,252222,-415556,-475556,-426667,-475556,1000000,-468889,736667,1000000,291111,647778,382222,-137778,-35556,537778,7778,485556,358889,-3333,138889,8889,530000,1000000,1000000,-338889,-740000,-533333,-751111,-533333,417778,-660000,421111,417778,-433333,65556,66667,1000000,275556,0,1000000,1000000,113333,271111,897778,0,-637778,-311111,671111,1000000,-472222,-21111,-472222,-194444,-201111,-1000000,-505556,905556,146667,-657778,-104444,-113333,931111,86667,0,424444,251111,-113333,-1000000,-940000,1000000,300000,82222,0,82222,-688889,86667,-961111,-1000000,126667,-347778,-618889,1000000,253333,-306667,33333,600000,0,-80000,-255556,-337778,-360000,65556,132222,1000000,132222,-354444,-5556,-342222,-665556,-534444,-13333,0,-146667,-440000,300000,1000000,0,186667,-113333,-328889,-25556,666667,1000000,366667,1000000,-11111,728889,267778,-322222,-333333,330000,610000,1000000,-33333,0,1000000,-146667,175556,626667,641111,0,-1000000,-300000,-1000000,1000000,-604444,-443333,300000,1000000,952222,-101111,-326667,-26667,173333,-440000,-366667,-182222,323333,215556,-251111,-84444,1000000,311111,-122222,-210000,0,415556,652222,132222,1000000,113333,300000,0,-215556,-71111,621111,954444,321111,954444,-56667,683333,1000000,-367778,-378889,284444,564444,546667,1000000,575556,226667,-558889,400000,1000000,100000,1000000,-535556,1000000,10000,-846667,-1000000,-194444,352222,1000000,-51111,0,257778,416667,216667,116667,216667,254444,212222,0,-56667,1000000,595556,342222,-113333,-328889,-547778,144444,477778,-155556,477778,-533333,206667,-254444,1000000,-855556,-192222,87778,1000000,-445556,-2222,82222,-302222,82222,404444,-64444,434444,93333,-628889,745556,1000000,53333,230000,47778,-70000,47778,894444,34444,657778,583333,3333,1000000,1000000,1000000,-755556,262222,-755556,-208889,-368889,-604444,413333,1000000,-186667,-580000,-120000,364444,-120000,-622222,0,-484444,0,302222,-600000,-460000,1000000,551111,-1000000,404444,-328889,-377778,-360000,-977778,-304444,502222,0,622222,137778,622222,1000000,22222,162222,1000000,404444,-328889,-377778,-360000,-977778,-304444,-622222,-22222,977778,711111,377778,2222,1000000,0,160000,-600000,-193333,600000,48889,0,157778,1000000,1000000,624444,733333,73333,1000000,1000000,1000000,542222,817778,817778,231111,-284444,-8889,-8889,-284444,-44444,-320000,1000000,1000000,-137778,-413333,964444,413333,-413333,-688889,137778,-413333,-1000000,-724444,1000000,173333,-377778,173333,-377778,-137778,-102222,-688889,-137778,1000000,-137778,-688889]],"14":[24,-1536051,[1000003,1000003,420542,355830,3,795108,389746,131731,-380850,377781,55444,1000000,1000000,199293,-1000000,599225,18727,427684,254883,-266205,-213037,-294110,-170753,1000000,-539701,-630346,-665742,19178,342197,-278886,50297,55383,-300043,-1000000,277950,329655,3,-173619,191724,663109,471956,1000003,-34844,1000003,587837,1000000,-642550,-20951,-140340,-1000000,-516855,633307,596986,1000000,668998,6462,48583,-285005,-384139,306006,-51629,-1000000,-174574,104189,722413,1000000,271489,-763193,-951042,1000003,585352,364181,1000003,221206,328179,-233616,407865,133247,1000000,-356382,676171,1000000,-183525,-174634,-534525,-346841,-684328,-590486,-309877,252294,1000000,41077,146545,61637,-338568,442258,-301702,-213569,-409721,-874678,-361582,1000000,367296,-421008,1000003,-324784,483675,-238388,720226,663913,189723,-95811,1000000,375949,-362830,-348805,-258885,126605,-522820,109216,126514,1000000,778725,-647369,300108,430215,-115026,-594726,-260416,7362,-147731,-323436,299047,717824,1000003,207810,-9764,283543,-4256,440889,207605,-95670,326343,341266,-329782,894460,1000000,304879,486189,914636,740469,154147,1000000,-1000000,73031,-798997,-593519,-504144,303151,-1000000,-219236,-597782,-1000000,1000000,-1000000,-355015,3,252447,-488759,146876,-269661,130956,-613856,-29223,285746,1000000,955262,328173,3884,876778,567396,233101,901454,-1000000,846149,-320913,-335388,-485210,592889,-888381,573650,-3430,-215105,758321,-54081,1000003,152375,3,-349993,-685752,351197,-253414,1000000,-310486,750513,-237875,-447468,1000000,-603319,192086,-1000000,-292253,-427790,-366961,604942,619610,536721,870760,979748,514786,-1000000,-162522,140595,85220,3,-174598,-507347,-614154,206867,-334069,-183144,-126585,794984,784078,1000000,-64236,-90103,172478,-315136,-154704,-38761,152871,711323,-359296,886596,1000000,693121,1000000,-965306,-388510,1000000,-31587,1000003,202393,3,-459332,-481339,-60450,351836,299952,-297234,-34528,45544,1000000,1000000,-644607,653134,-1000000,35177,554958,239028,-424781,19354,557078,980201,-179916,724166,714100,-808485,-603082,-440676,-511600,-256289,309285,-430487,590973,-149824,13278,307978,1000000,630878,-680414,153517,-186287,234826,468860,524688,820297,900824,856442,882650,-113155,1000000,331211,-364124,1000003,445229,-405188,-490712,-140590,913287,-174132,-1000000,-329016,-643054,36727,-959498,1000000,-220726,590480,24265,-349363,76307,40614,651966,883739,-652934,251147,1000000,132043,398243,367739,311927,480719,745074,193501,-59167,1000000,876833,782077,1000000,1000000,-598919,-144198,-149691,-847062,-548110,-472705,197231,607559,-490092,71415,301221,138538,1000000,450298,-20052,1000000,467537,325124,-281134,-646583,-360141,75952,0,1000000,1000000,-678145,-257017,-488867,-389097,-576634,-954364,565878,-1000000,-1000000,-134116,1000000,-128079,-1000000,1000000,503607,561520,209487,585424,747511,131615,1000000,-557281,-93706,-141275,-252505,-124315,0,-699165,899057,-14747,-243681,-12807,1000000,59343,569470,-165611,-661419,-1000000,-634028,-368810,39882,642685,-215988,579835,1000000,-558016,-744771,-127283,-649308,-385731,-182953,-116721,358508,-576326,558220,-116191,-436279,-362754,-36418,0,597405,-174517,492226,1000000,1000000,-1000000,-658281,315212,621769,365702,677903,870273,519065,1000000,-42328,-596808,-448982,-1000000,674983,-532601,-252881,-668678,-1000000,-322253,1000000,1000000,-945932,-638979,773011,-477611,338220,258294,295523,18171,260844,442455,1000000,596063,-414685,-179131,-584212,-650982,1000000,368269,-1000000,-781410,-161981,-616598,1000000,227875,1000000,-1000000,-323368,-360502,-932234,-209863,709216,949441,139643,372099,-191549,959665,1000000,-206994,515241,299767,308954,-1000000,-507699,-385527,-703607,162040,35373,900346,49500,69117,3576,1000000,709849,-146894,588122,-1102,382074,1000000,-838881,-966692,-346305,1000000,1000000,28638,268803,-80931,349524,488568,483543,1000000,492156,-245637,-733082,-1000000,-232013,-258631,468276,-31639,737194,-144984,436060,591676,1000000,1000000,50838,-59189,1000000,580017,119440,421846,-30619,392273,50648,282863,440743,42311,-34746,717696,1000000,-410701,-192070,-350096,91960,-273394,-619206,54657,-153801,616112,166441,1000000,1000000,1000000,-414983,889979,975128,1000000,414703,-668540,514235,81202,-280661,1000000,-34604,1000000,-92375,666116,-83242,213810,389952,255178,45941,-129508,1000000,-471082,-32584,265709,149156,-218241,1000000,-823257,-345180,938071,760292,1000000,136650,-377178,729131,30277,331087,1000000,18510,-286310,500627,-318834,-1000000,1000000,-66426,-159254,-598836,19505,-976445,260015,1000000,16906,905461,-1000000,-1000000,-1000000,439020,-590573,-1000000,1000000,-428765,-93180,-486603,-1000000,1000000,1000000,-1000000,1000000,1000000,-6775,-1000000,1000000,281568,-1000000,25468,750588,-207965,1000000,1000000,1000000,-1000000,1000000,-218282,-235601,98454,-1000000,-505586,526582,46726,1000000,-828271,-684090,553270,1000000,1000000,-495607,-1000000,1000000,-1000000,-689943,1000000]]}
from pathlib import Path
PRIMAL=Path(__file__).with_name('2026-12-20-rank38-396-null-far-word-primal.txt').read_text().strip()
def pairrows(bank,x,mode):
 A,H,W,V,Q2,ops,pairs,U,Y,nr,dsc=bank
 n=39;K=12*np.eye(n,dtype=np.int16)+2-H-H@H;vx=V[x];wanted=2-vx-vx@H
 assert wanted.sum()==48 and nr[x]==0 and dsc in (1,2,4)
 tag={p:i for i,p in enumerate(combinations(range(3,39),2))}
 rhs=[int(K[i,j]-vx[i]*vx[j]) for i,j in tag]+[int(wanted[j]) for j in range(3,39)]
 out={}
 rt=(4-Y@U[x])%7
 for choice in (0,1):
  cand=(np.arange(len(W))!=x)&(V@vx+choice<=2)
  if mode:cand&=(rt==choice)
  if choice:
   cand&=~(((V@(H+np.eye(n,dtype=np.int16))>=2)[:,W[x]]).any(1))
   cand&=V[:,wanted==0].sum(1)==0
  for i,j in combinations(W[x],2):
   if K[i,j]==1:cand&=~((V[:,i]==1)&(V[:,j]==1))
  ix=np.where(cand)[0]
  for k,(_,lf,sq,_,_,unit,scale,dd,J0) in enumerate(ops):
   G=(unit+scale*vx).astype(object)@J0
   off=(unit+choice*scale)*dd-unit*G.sum()-scale*G[W[ix]].sum(1)
   ix=ix[off*off<=Q2[x,k]*Q2[ix,k]]
  for i in ix:
   w=tuple(map(int,W[i]));inds=[tag[p] for p in combinations(w,2)]
   if choice:inds += [len(tag)+j-3 for j in w]
   out[int(i),choice]=inds
 return out,rhs
def run():
 pi=(2,4,6,8,9,7,0,10,11,1,5,3);oo=symorbs(M396);assert oo[5]==(pi,128) and sum(m for _,m in oo)==4096
 H=triH(pi);assert gramrank(intmat(H,-1,3,4))==(36,4)
 ss=list(graph_sym(pi));assert len(ss)==24 and len(set(ss))==24
 for f in ss:
  assert sorted(f)==list(range(39)) and all(((H[i]>>j)&1)==((H[f[i]]>>f[j])&1) for i,j in combinations(range(39),2))
 bank=fastbank(pi);W=bank[2];nr=bank[-2];assert len(W)==69432 and sum(nr==0)==9156
 orb=dict(orbits0(pi,W,nr));assert len(orb)==386
 for k,(mult,bt,y) in CERTS.items():
  x=int(k);assert orb[x]==mult
  cols,b=pairrows(bank,x,1);assert len(y)==len(b)
  assert min(sum(y[j] for j in v) for v in cols.values())>=0
  assert sum(a*q for a,q in zip(y,b))==bt<0
  print(x,W[x].tolist(),len(cols),mult,bt)
 cols,b=pairrows(bank,6,0);den,data=json.loads(zlib.decompress(base64.b64decode(PRIMAL)));den=int(den)
 assert len(data)==541 and den.bit_length()==398 and den>0 and len(set((i,e) for i,e,u in data))==len(data)
 c=[0]*len(b)
 for i,e,u in data:
  u=int(u);assert u>0
  for j in cols[i,e]:c[j]+=u
 assert c==[den*q for q in b]
 print('Exact pre-rank relaxation control:',len(data),'positive weights, denominator bits',den.bit_length())
if __name__=='__main__':run()
