import itertools as It
from collections import defaultdict,Counter
from fractions import Fraction as Fr

G=range(6);sizes=[1,1,2,12,12,71]
keys=[];I={}

def key(k):
 if k not in I:I[k]=len(keys);keys.append(k)
 return I[k]
D=key(('D',));eq=[];eb=[];ub=[];uu=[]
def ADD(pairs,b,flag):
 r=defaultdict(int)
 for j,c in pairs:r[j]+=c
 (eq if flag else ub).append(r);(eb if flag else uu).append(b)
def E(a,b=0):ADD(a,b,1)
def U(a,b=0):ADD(a,b,0)
x=[key(('sites',g))for g in G]
T=[[],[],[],[],[],[]];ZP={}
def star(g,n,arr):
 assert sum(n0 for a,b,n0 in arr)==7
 t=tuple(sorted(tuple(sorted((a,b)))for a,b,n0 in arr for _ in range(n0)))
 T[g].append(t);ZP[g,len(T[g])-1]=n
star(0,1,[(2,3,2),(3,3,5)]);star(1,1,[(2,4,2),(4,4,5)])
star(2,2,[(0,3,1),(1,4,1),(5,5,5)])
for g,h in ((3,4),(4,3)):
 p=g-3
 star(g,10,[(p,g,1),(h,5,2),(5,5,4)])
 star(g,2,[(p,2,1),(h,5,1),(5,5,5)])
for t in range(3): star(5,None,[(3,4,t),(3,5,2-t),(4,5,2-t),(5,5,3+t)])
for t in range(2): star(5,None,[(2,5,1),(3,4,t),(3,5,1-t),(4,5,1-t),(5,5,4+t)])
edge={};trs=defaultdict(lambda:defaultdict(list))
for gs in G:
 zz=[];bl=defaultdict(list);xsum=[]
 for tt,ms in enumerate(T[gs]):
  z=key(('z',gs,tt));zz.append((z,1))
  if ZP[gs,tt] is not None:E([(z,sizes[gs])],ZP[gs,tt])
  for (a,b),num in Counter(ms).items():
   ty=tuple(sorted((gs,a,b)));trs[ty][gs].append((z,Fr(sizes[gs]*num,ty.count(gs))))
  lab=[t for m in ms for t in (m,m[::-1])]
  def arr(ar):return tuple(sorted(lab[i]for i in ar))
  def cat(size):return Counter(arr(t)for t in It.combinations(range(14),size)if len({i//2 for i in t})==size)
  a4,a3,a2=cat(4),cat(3),cat(2);R=defaultdict(dict);P=defaultdict(dict)
  for co,n4 in a4.items():
   co0=tuple(a for a,_ in co)
   if False:continue
   if False:continue
   ix=key(('bl',gs,tt,co));xsum.append((ix,1))
   for h,n in Counter(co0).items():bl[h].append((ix,n))
   for trio,v in Counter(tuple(t)for t in It.combinations(co,3)).items():R[trio][ix]=v
   for a,b in It.combinations(range(4),2):
    p=(co[a],co[b]);rem=tuple(co[v] for v in range(4) if v not in (a,b));P[p,rem][ix]=P[p,rem].get(ix,0)+1
  for t,cs in R.items():U(list(cs.items())+[(z,-a3[t])])
  for p,m2 in a2.items():
   sub=Counter(lab)
   for t in p:sub[t]-=1;sub[t[::-1]]-=1
   sub={t:v for t,v in sub.items()if v}
   for mask in range(1,1<<len(sub)):
    good={t for i,t in enumerate(sub)if mask>>i&1};sz=sum(sub[t]for t in good)
    if sz%2==0 or sz<3:continue
    coeff=defaultdict(int)
    for (pp,rem),ur in P.items():
     if p==pp and all(t in good for t in rem):
      for ix,v in ur.items():coeff[ix]+=v
    if coeff:U(list(coeff.items())+[(z,-m2*(sz//2))])
 E(zz,1);E(xsum+[(x[gs],-1)])
 for h,bb in bl.items():edge[gs,h]=[(j,n*sizes[gs])for j,n in bb]
for g in G:
 for h in range(g):
  if (g,h)in edge:E(edge[g,h]+[(j,-n)for j,n in edge[h,g]])
for tb in trs.values():
 gs=list(tb)
 for g in gs[1:]:E(tb[gs[0]]+[(j,-v)for j,v in tb[g]])
E([(key(('z',5,t)),71)for t in range(3)],51)
E([(x[i],sizes[i])for i in G]+[(D,-16)])

CERT=[[[25,7,64],[28,1,192],[32,11,96],[36,11,96],[61,1,8],[62,11,64],[63,11,64],[64,7,32],[65,7,32],[66,7,32],[76,1,8],[78,7,32],[90,7,32],[92,5,16],[104,5,16],[118,5,16],[127,1,64],[131,1,32],[133,7,32],[135,5,16],[147,5,16],[160,1,8],[161,11,64],[162,11,64],[163,7,32],[164,7,32],[165,7,32],[175,1,8],[177,7,32],[189,7,32],[191,5,16],[203,5,16],[217,5,16],[226,1,64],[230,1,32],[232,7,32],[234,5,16],[246,5,16],[253,71,128],[255,71,128],[258,71,128],[259,71,128],[260,71,64],[262,71,64],[266,71,64],[267,71,128],[270,71,64],[271,71,128],[272,71,64],[349,71,64],[377,71,64],[382,213,256],[386,71,384],[391,355,768],[393,71,384],[401,71,384],[402,71,256],[412,213,128],[422,71,256],[424,71,256],[428,71,128],[461,71,384],[462,71,384],[464,71,128],[472,71,128],[475,71,768],[476,71,768],[500,71,64],[542,71,192],[558,71,192],[560,71,128],[562,71,128],[563,71,64],[582,71,768],[586,71,256],[590,355,384],[603,71,96],[612,355,768],[617,71,128],[619,71,128],[622,355,768],[623,1349,768],[631,213,256],[648,71,256],[653,213,128],[655,71,192],[665,213,256],[679,71,256],[691,213,256],[749,71,128],[756,355,768],[757,71,96],[758,2059,13440],[764,71,384],[766,1349,1680],[774,2769,4480],[778,1633,13440]],[[2,41,64],[5,41,64],[6,355,32],[8,-1,8],[9,423,64],[10,773,128],[12,-3,4],[13,425,64],[14,775,128],[16,-3,4],[17,5751,32],[18,-71,16],[19,3,16],[20,3,16],[21,17,128],[22,3,64],[23,17,128],[24,3,64],[26,5,128],[27,3,128],[28,3,128],[35,-27,64],[37,1,64],[41,-1,16]]]
rho=Fr(45,64); bound=Fr(11565,32)-4*rho
rhs=Fr(0);diff=[Fr(-(i==D))+rho*((i==x[0])+(i==x[1]))for i in range(len(keys))]
assert (len(keys),len(ub),len(eq))==(198,779,42)
for t,(rs,bs,pts) in enumerate(((ub,uu,CERT[0]),(eq,eb,CERT[1]))):
 assert len({i for i,a,b in pts})==len(pts)
 for i,a,b in pts:
  assert 0<=i<len(rs) and b>0 and (t or a>0)
  u=Fr(a,b);rhs+=u*bs[i]
  for j,v in rs[i].items():diff[j]+=u*v
assert min(diff)>=0 and rhs==bound
assert int(bound+4*rho)==361 and int(bound+8*rho)<=365 and int(bound+24*rho)<=375
print('PASS: non, 198 columns,', len(CERT[0]),'+',len(CERT[1]),'exact multipliers; D <=',bound,'+',rho,'times (d_p + d_q).')
