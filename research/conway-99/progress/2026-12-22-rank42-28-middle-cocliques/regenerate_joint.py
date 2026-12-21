from pathlib import Path
import sys,math,json,itertools
from fractions import Fraction as F
from collections import defaultdict,Counter
from functools import cache
from flint import fmpq_mat as Q
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D/'source/unpublished-neighbor-sieve/shared-norm-18'))
from higher_moments import rows,projections,SHIFTS,GRAM,dot,times
from site_degree_ten import values
from original_site_populations import hp,fourier
src=(D/'hoff-source.py').read_text().split('def main():')[0];Z={};exec(src,Z)
arg=sys.argv[1];permit={divmod(int(f),100)for f in arg.split(',')};Z['illegal']|={(0,18),(0,24),(1,27)};Z['illegal']-=permit
basic=Z['basic']; sd=[None,*SHIFTS];tab={(sh,n):projections(sh,n)for sh in sd for n in (1,2,3)};raw=rows();ch=[((1,25),(0,16),8),((1,27),(0,18),9),((1,27),(2,26),2),((0,26),(1,21),8)]
for r in raw:
 for a,b,m in ch:r[b]=r.get(b,0)-m*r.get(a,0)
keys=sorted(set().union(*raw,*(v.keys()for v in tab.values())))
def trans(s,z,cc,xx):
 a,t,d,j=z;g=4-7*s;aa=a+2*cc+xx;l=(aa+4)//9
 return (aa-9*l,t+22*cc**2+23*xx**2+2*cc*xx*g+2*cc*d+2*xx*(7*j+2*a)-22*aa*l+99*l*l,d+22*cc+g*xx-22*l,j-s*cc+3*xx+l)
@cache
def can(s,z):
 seq=[trans(s,z,c,x)for c in range(-3,4)for x in range(-3,4)]
 if not all(basic(*r[:2])for r in seq):return None
 seq+=[(-a,t,-d,-j)for a,t,d,j in seq]
 return min(seq,key=lambda z:(9*z[1]-11*z[0]**2,z))
atoms=set();by=defaultdict(list)
for s,(a,t) in itertools.product((0,1),keys):
 if not basic(a,t):continue
 g=14-63*s
 for d in range(-math.isqrt(22*t),math.isqrt(22*t)+1):
  if (d-4*a)%7:continue
  if (a,t)==(2,30)and d not in (1,8,15):continue
  for j in values(a,t):
   u,v=9*d-22*a,63*j+7*a
   if 196*u*u-2*g*u*v+154*v*v>(154*196-g*g)*(9*t-11*a*a):continue
   v=can(s,(a,t,d,j))
   if v is None:continue
   k=(s,v);atoms.add(k);by[s,a,t].append((d,j,k))
os=sorted(atoms);ix={a:i for i,a in enumerate(os)};N=len(os); rows0=[];rhs=[];im=[];ib=[]
def eq(r,c=0):rows0.append(r);rhs.append(c)
def inq(r,c=0):im.append(r);ib.append(c)
def lin(*p):return [sum(c*q for (c,r),q in zip(p,v))for v in zip(*(r for c,r in p))]
def se(s,a,t,coef):
 r=[0]*N
 for d,j,k in by[s,a,t]:r[ix[k]]+=coef(d,j)
 return r
def tot(a,t,s=0):return se(s,a,t,lambda d,j:1)
def anl(a,t,h,s=0):return se(s,a,t,lambda d,j:int(d==h))
for a,t in keys:
 ds=sorted({d for s in (0,1)for d,j,k in by[s,a,t]})
 for h in ds:
  eq(lin((1,anl(a,t,h,0)),(-1,anl(a,t,h,1))))
  eq(se(1,a,t,lambda d,j:int(d==h)*(22*j+h)))
  eq(se(0,a,t,lambda d,j:int(d==h)*(77*j+11*a-h)))
 eq(lin((22,se(1,a,t,lambda d,j:j*j)),(77,se(0,a,t,lambda d,j:j*j)),(-t,tot(a,t))))
for r in raw:eq(lin(*[(w,tot(a,t))for (a,t),w in r.items()]))
eq(tot(0,0),1);eq(anl(2,22,22),1)
for a,t,d,m in [(1,23,-3,22),(1,23,4,77),(2,36,1,308),(2,36,8,385),(3,39,5,154),(3,39,12,77),(0,42,-7,1386),(0,42,0,5544),(0,42,7,1386)]:inq(anl(a,t,d),m)
inq(lin((1,tot(1,23)),(-7,tot(0,14))),99);inq(lin((-1,tot(0,14))),-4);l=48;inq(tot(2,22),l)
inq(lin((1,tot(0,14)),(-l,anl(2,22,15))))
inq(lin((4,tot(3,39)),(-88,tot(2,22)),(7,tot(0,14)),(-l,anl(1,23,-3))),924-22*l)
inq(lin((5,tot(2,30)),(-l,anl(2,30,15))))
for d in (-2,5,12,19,26):
 v=[(1,anl(3,39,d))]
 for u in (1,8,15,22):
  if u-3==d:v.append((-u,anl(2,22,u)))
  if u+4==d:v.append((u-22,anl(2,22,u)))
 inq(lin(*v), {5:154,12:77}.get(d,0))
for dd,up in [(1,4),(8,2),(15,0)]:
 r=se(1,2,30,lambda d,j:int(d==dd)*(up-22*int(j==1)));inq(r)
def hr(sh,n,h,s,xx,cc,de):
 vec=[0]*N;v2=63*(154*cc*cc+196*xx*xx+2*(14-63*s)*xx*cc)+9*dot(h,times(GRAM,h));scale=3 if sh is None else 1
 for (a,t),wl in tab[sh,n].items():
  bs=by.get((s,a,t))
  if not bs:continue
  wg=Counter(scale*dot(w,h)for w in wl)
  for d,j,k in bs:
   ip=(9*d-22*a)*cc+(63*j+7*a)*xx
   vec[ix[k]]+=(1+(a!=0))*sum(w*Z['harmonic'](de,ip+g,v2,2*n)for g,w in wg.items())
 return vec
order=[2,4,6,8,10,14]; dirs=[(0,0,0,0),(1,2,3,1),(1,-1,1,-2),(2,-1,1,2)]
for s in (0,1):
 for de in order:
  for c,x in [(1,0),(1,1),(1,-1),(0,1),(2,1)][:min(de+1,5)]:
   for sh,h in itertools.product(sd,dirs):
    v,w,z=[hr(sh,n,h,s,x,c,de)for n in (1,2,3)]
    if de==2:eq(lin((1,w),(48,v)));eq(lin((1,z),(195804,v)))
    else:
     n,m={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[de];eq(lin((1,z),(-n,v),(-m,w)))
  print('harm',s,de,flush=True)
def native44():
 for s in (0,1):
  for de in (0,4,6,8,10,12,14,16):
   for c,x in [(1,0),(1,1),(1,-1),(0,1),(2,1)][:min(de+1,5)]:
    G=154*c*c+196*x*x+2*(14-63*s)*x*c
    for fr in fourier(42,de):
     cols=[]
     for h,sec,m in [(h,'G',fr[h])for h in range(22)if fr[h]]+[(7*h,'C',fr[22+h])for h in range(4)if fr[22+h]]:
      for a,t in [(0,2*h),(3,2*h+11)]:
       if not by.get((s,a,t)):continue
       fac=m*(1+(a!=0))*(1 if sec=='C' or (9*t-11*a*a)%7==0 else 8)
       cols.append((fac,se(s,a,t,lambda d,j:hp(de,c*(9*d-22*a)+x*(63*j+7*a),9*G*2*h,44))))
     if cols:eq(lin(*cols))
native44()
# Sparse rows RREF in integer blocks to avoid memory blowup. Prefer high norm pivots for well-scaled exact chart.
perm=sorted(range(N),key=lambda i:9*os[i][1][1]-11*os[i][1][0]**2,reverse=True)
rows0=[r+[c]for r,c in zip(rows0,rhs)if any(r) or c];print('size',N,len(rows0),flush=True)
ac=[]
for ii in range(0,len(rows0),160):
 blk=[r for r in rows0[ii:ii+160]];mat=ac+[[r[j]for j in perm+[N]]for r in blk];R,rk=Q(mat).rref();ac=R[:rk,:] if False else [[R[i,j]for j in range(N+1)]for i in range(rk)]
print('rank',rk,flush=True);R=Q(ac);piv=[next(j for j in range(N+1)if R[i,j])for i in range(rk)]
if N in piv:print('bad eq');sys.exit()
free=[j for j in range(N)if j not in piv]
vm={perm[p]:[-F(str(R[i,j]))for j in free]+[F(str(R[i,N]))]for i,p in enumerate(piv)}
vm.update({perm[c]:[F(c==j)for j in free]+[F()] for c in free})
def red(r):return [sum(c*q for c,q in zip(r,z)if c)for z in zip(*(vm[i]for i in range(N)))]
irs=[lin((1,red(r)),(-c,[0]*len(free)+[1]))for r,c in zip(im,ib)]+list(vm.values())
sh={str((a,t)):red(tot(a,t))for a,t in keys}
j={'n':len(free),'rows':[[str(x)for x in r]for r in irs],'sh':{k:list(map(str,v))for k,v in sh.items()}}
j['at']={str((a,t,i)):[str(z/99)for z in red(lin((22,se(1,a,t,lambda d,k:int(k==i))),(77,se(0,a,t,lambda d,k:int(k==i)))))]for a,t in keys for i in values(a,t)}
j['target']={'230.8_hits_minus_1':[str(z) for z in red(lin((22,se(1,2,30,lambda d,j:int(d==8 and j==1))),(-1,anl(2,30,8))))], '230.8_hits':[str(z) for z in red(se(1,2,30,lambda d,j:22*int(d==8 and j==1)))], **{str((a,t,l)):[str(z)for z in red(anl(a,t,l))] for a,t,l in [(2,30,8),(2,30,15),(0,26,7),(1,23,-3)]}};
(D/('hoff2site-'+arg+'.json')).write_text(json.dumps(j,separators=(',',':')))
