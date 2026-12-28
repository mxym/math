from pathlib import Path
from itertools import product,combinations,combinations_with_replacement
import runpy
G=runpy.run_path(str(Path(__file__).with_name('joint.py')));Z=G['Z'];R=G['R'];ids=G['ids'];pop=G['g']['pop']
def gen(k,l,t,A,BU,ms,original):
 c=G['chart'](k,0);h=G['chart'](l,t);S=[1]*28+[pop[j]-BU.count(j)for j in range(2,10)];assert sum(S)==99
 B=range(36);bt=BU+tuple(range(2,10));F=[c[2]+(0,)*20,h[2][:4]+(0,)*12+h[2][4:]+(0,)*8]
 Y=[[(2 if i==0 else -2 if i==1 else (Z[t]-(t in(3,4))+(t in(5,6)))//2)-val for i,(t,val)in enumerate(zip(bt,f))]for f in F]
 arms=[[y0==s for y0 in y]for y in Y for s in(1,-1)];assert all(sum(n*a for n,a in zip(S,y))==13 for y in arms)
 profiles={v:[R[v]]for v in range(9)};profiles[9]=[(0,0,c,a,2-c-a,b,2-c-b,dd,ee,10+c-dd-ee)for c in(0,1)for a,b,dd,ee in product(range(3),range(3),range(4),range(4))if max(a,b)<=2-c and a+b+dd-ee==2-c]
 ret=[]
 for i,t,m in [(i,BU[i],A[i])for i in range(28)]+[(26+t,t,m)for t,m in original]:
  co=[(m&v).bit_count()for v in ms];xx=tuple(m>>j&1 for j in range(28))
  for d in profiles[t]:
   if any(a>b for a,b in zip(co,d)):continue
   v=xx+tuple(d[j]-co[j]for j in range(2,10));assert sum(v)==14
   ds=[sum(a*n for a,n in zip(a0,v))for a0 in arms]
   if any(ds[2*j]-ds[2*j+1]!=-4*Y[j][i] or (Y[j][i]==0 and ds[2*j]>5)for j in(0,1)):continue
   es=[a[i]*v0 for a,v0 in zip(arms,ds)]
   if max(es)>3 or any(a[i] and v0>1+(i in(0,1))+(m>>(j%2)&1)for j,(a,v0)in enumerate(zip(arms,ds))):continue
   ret.append((i,tuple((k,u)for k,u in enumerate(v)if u),tuple(es)))
 return S,ret
def audit(S,ret,data):
 P=list(combinations(range(36),2));N=list(combinations_with_replacement(range(36),2));pi={v:36+i for i,v in enumerate(P)};ni={v:36+len(P)+i for i,v in enumerate(N)};L=36+len(P)+len(N)
 base=S+[0]*len(P)+[2*S[i]*S[j]+12*S[i]*(i==j)for i,j in N]
 for ep,em in product((2,3),repeat=2):
  key=str(ep)+str(em);gap,n,prs=data[key];w=dict(prs);assert len(w)==len(prs)
  rhs=base+[2*ep,2*ep,2*em,2*em];assert all(0<=i<len(rhs)for i in w)and gap==-sum(rhs[i]*z for i,z in w.items())>0;seen=0
  for i,D,e in ret:
   if any(v>b for v,b in zip(e,(ep,ep,em,em))):continue
   z=w.get(i,0)+sum(w.get(L+j,0)*v for j,v in enumerate(e))
   for j,v in D:
    if j!=i:z+=(1 if i<j else -1)*w.get(pi[tuple(sorted((i,j)))],0)*v
    if j>=i:z+=w.get(ni[i,j],0)*v
   for (j,x),(k,y)in combinations_with_replacement(D,2):z+=w.get(ni[j,k],0)*x*y
   assert z>=0;seen+=1
  assert seen==n
