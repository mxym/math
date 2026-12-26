from math import isqrt
def amin(a,b):return max(0,a,-b)
def matreg(n,k,S=32):
 good={}
 def add(e,a,b):
  if e not in good:good[e]=[a,b]
  else:good[e]=[min(a,good[e][0]),max(b,good[e][1])]
 r=n-k-1;l0=27+n;best=-1;witness=None
 for e in range(n*l0//18+1):
  j=2*e//n;ml=(2*j+1)*2*e-n*j*(j+1)
  H=14*n-2*e;j=H//(99-n);sh=(2*j+1)*H-(99-n)*j*(j+1)
  mh=min((2*(2*l0-63)*9*e+n*l0*(63-l0))//81,((l0-36)*2*e+4*l0*n)//9,12*n-2*e+2*n*n-sh)
  if ml>mh:continue
  for u in range(max(0,2*e*S//n,isqrt(ml*S*S//n)),l0*S//9+1):
   v=u+1
   hi=min(mh,n*v*v//(S*S));hi-=hi%2
   if ml>hi:continue
   l1=4*k*S-v;h1=4*k*S-u
   l2=max(0,(2*e-16*k)*S*S-v*v);h2=(2*e-16*k)*S*S-u*u
   if l2>h2:continue
   V=r*h2-amin(l1,h1)**2
   if V<0:continue
   p0=12*r*S*S-S*l1-l2
   if p0<0:continue
   pp=[l1*l2,h1*l2,l1*h2,h1*h2];pm=min(pp);px=max(pp)
   for t in range(e//3+1):
    l3=(6*t+64*k)*S**3-v**3;h3=(6*t+64*k)*S**3-u**3
    mx=(3*hi-4*e-6*t-256*k)*S**4-u**4
    g1=amin(12*S*S*l1-S*h2-h3,12*S*S*h1-S*l2-l3)
    if not p0 and g1:continue
    mx=min(mx,12*S*S*h2-S*l3+(-(g1*g1//p0) if p0 else 0))
    D=r*mx-l2*l2;R=amin(r*l3-px,r*h3-pm)
    if D<0 or V*D<R*R:continue
    # additionally preserve the scalar localizing minors for x+4 and 3-x
    if (3*S*r-l1)*(3*S*h2-l3)<amin(3*S*l1-h2,3*S*h1-l2)**2:continue
    if (4*S*r+h1)*(4*S*h2+h3)<amin(4*S*l1+l2,4*S*h1+h2)**2:continue
    # Fourth moment test at the upper degree squared sum gives existence at this e (relax to all m geometrically possible).
    add(e,ml,hi);break
 return good

import inspect,importlib.util as il,sys,collections
f=il.spec_from_file_location('pr',sys.argv[1]+'/verify.py');pr=il.module_from_spec(f);f.loader.exec_module(pr)
def run():
 p=matreg(35,7,128);assert sorted(p)==list(range(110,120))
 counts=[];valid=[]
 for tri in range(40):
  # exclude t>e−114 for e=110..119. For e<114 the inequality applies even at t=0.
  lo=110;hi=min(119,113+tri)
  src=inspect.getsource(pr.both).replace('for e in range(n*(27+n)//18+1):',f'for e in range({lo},{hi+1}):')
  glob=pr.__dict__.copy();exec(src,glob);rows=glob['both'](35,7,tri,32)
  valid += [(tri,e,m,c)for e,m,c,r in rows if pr.walkcut(35,7,e,tri,m,c)]
  counts.append(len(rows))
 print('35/7 graph, e−t<114:',sum(counts),counts,'physical walk relaxations',valid,flush=True)
 assert not valid
if __name__=='__main__':run()
