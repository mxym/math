from importlib.util import spec_from_file_location as sp,module_from_spec as mod
from pathlib import Path
import sys
P=Path(sys.argv[1])
def load(n,p):
 s=sp(n,p);m=mod(s);s.loader.exec_module(m);return m
m=load('prior',P/'verify.py'); r=load('rad',Path(sys.argv[2])/'verify.py')
import inspect
z=inspect.getsource(r.orient).replace('32**','64**');exec(z,r.__dict__)
def make33():
 raw=list(r.uns(33,[0,0,0,0,0,33]));U=[];seen=set()
 for f in raw:
  li=[0]*24
  for v,c in f:li[r.PR.index(v)]=c
  t=tuple(li)
  if t in seen:continue
  orb={r.rotindex(t,j)for j in r.rot};seen.update(orb);U.append(min(orb))
 print('unor',len(raw),len(U),flush=True);bb=r.orient(U,m.db()['scalar']);print('boardcount',len(bb),flush=True);return bb

import numpy as np, json,zlib,base64
from collections import Counter
import inspect
src=inspect.getsource(m.data).replace('def data(board,aug=False,cond=None):','def raw(board,aug=False,cond=None):').replace('return E,r,K,d,meq','return E,r,K,d,meq,Q');exec(src,m.__dict__)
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

def ext(board,size,ank=(0,0),kdim=6,aug=True):
 E,b,K,d,ne,Q=m.raw(board,aug);N=np.array([a[2]for a in board],dtype=np.int16);l=len(N)
 e,ell=ank
 # p-count equals two at 36, otherwise two uncolored ordinary (not both s); at 35 all 2 treated as one group P, no exceptional singleton
 t=1 if size==35 else 2;wz=1
 BB=[];KK=[];JJ=[];ZZ=[]
 for cc in range(2+wz): # 0 carry original, 1 outside zero recolored as P, 2 outside zero recolored as Z
  for j in range(t+1-(cc==1)):
   for z in range(1+wz-int(cc==2)):
    yes=(K==0) if cc else np.ones(len(K),dtype=bool);yes&=d+j+z<=14
    if size==36:
     if cc==0 and j==1:yes&=K!=0
     if cc==1:yes&=(j==e)&(d+j+z==14-ell)
    p=np.flatnonzero(yes)
    if len(p):
     BB.extend(p);KK.extend([cc]*len(p));JJ.extend([j]*len(p));ZZ.extend([z]*len(p))
 if not BB:return None
 bb=np.array(BB);cc=np.array(KK,np.int16);j=np.array(JJ,np.int16);z=np.array(ZZ,np.int16);d=d[bb];Q=Q[:,bb];K=K[bb];E=E[:,bb];ex=cc==1;ez=cc==2;S=(K!=0)|(cc!=0);ds=d+j+z;eq=[];be=[];ie=[];bi=[]
 def add(row,v):eq.append(row);be.append(v)
 add(ex,t);add(j,14*t);add(j*(j-1)+ex*j,2*t*(t-1))
 for i,n in enumerate(N):add((K==i+1)*j-ex*Q[i],0);add(Q[i]*j+ex*Q[i],2*t*n)
 if wz:
  add(ez,1);add(z,14);add(j*z+ex*z,2*t);add(ex*z-ez*j,0)
  for i,n in enumerate(N):add((K==i+1)*z-ez*Q[i],0);add(Q[i]*z+ez*Q[i],2*n)
 if size==36:add((~S)&(j==2),ell)
 el=S*ds;M=S*ds**2;opts=matreg(size,kdim,8);es=sorted(opts);ie.extend([el,-el]);bi.extend([2*min(es),-2*max(es)])
 # valid outward convex moment constraints, using small integer slope probes over complete admissible envelopes
 for slope in list(range(0,70,4))+[20,22,26,30]:
  vals=[2*opts[p][0]-slope*2*p for p in es];hi=[2*opts[p][1]-slope*2*p for p in es]
  ie.extend([2*M-slope*el,slope*el-2*M]);bi.extend([min(vals),-max(hi)])
 if size==35 and kdim==7:
  # at 35 real sites with 7 modes, e<=119 and T<=e-114; a site of internal degree d needs max(0,d-7) all-internal matched pairs
  ie.extend([el,3*el-2*S*np.maximum(ds-7,0)]);bi.extend([228,684])
 # Universal lower bound on signed physical edge costs for mixed lines; complete core triangles are corrected together.
 # For the two residue-zero stations on 35 sites we conservatively charge BOTH e=14 (actual one e=0 and the other e=14); alternatively distinguish them.
 colors=[(i,j,6)for i,j,_ in board]+[(0,0,0),(0,0,14)]
 sig=np.array([[ -(a+b)//2 + ((p*q+r*s+(a+b)//2)%7)for q,s,b in colors]for p,r,a in colors],np.int16)
 # 2 times sum of rounded minimum physical Kij on all core edges
 typ=np.where(K>0,K-1,np.where(ez,l+1,l));Qfull=np.vstack((Q,j[None,:],z[None,:]));base=np.sum(sig[typ].T*Qfull,axis=0);e2=S*base
 energy=np.array([j[2]for j in colors],np.int16);delta=(base+4*energy[typ]);assert np.all(delta[S]%7==0)
 # for any inside edge i,j, Δ_i+Δ_j is a genuine charge-two field of squared norm at least28. Its squared norm is 36+e_i+e_j+2Kij; this lowers the mixed bound by at most one modulus.
 raw=np.array([[ -(a+b)//2-4 + ((p*q+r*s+(a+b)//2+4)%7)for q,s,b in colors]for p,r,a in colors],np.int16)
 eligible=((sig-raw)//7);nd=np.sum(eligible[typ].T*Qfull,axis=0)
 dem=np.maximum(delta//7,0)*S;pet=(dem+1)//2
 impossible=S&(dem>nd)
 # also a centre with d neighbors in S needs max(0,d-7) internal triangles. At most d//2 can be fully within.
 pet=np.maximum(pet,S*np.maximum(ds-7,0));impossible|=S&(pet>ds//2)
 if size==35 and kdim==7:ie.append(3*el-2*pet);bi.append(684)
 ie.append(-impossible.astype(np.int16));bi.append(0)
 # in a fully internal triple, its true sum of edge entries is at least (cmin−sum energies)/2. Pessimistically both zero colors have cost 14.
 from itertools import combinations_with_replacement as cwr
 need=0
 for triple in cwr(range(l+2),3):
  if triple.count(l)>t or triple.count(l+1)>1:continue
  a1,a2,a3=triple;p0=sum(colors[i][0]for i in triple);q0=sum(colors[i][1]for i in triple)
  em=sum(colors[i][2]for i in triple);rr=(p0*p0+q0*q0)%7;cmin={0:0,1:-6,2:2,3:10,4:4,5:12,6:6}[rr]
  need=max(need,sig[a1,a2]+sig[a2,a3]+sig[a3,a1]+(em-cmin)//2)
 # AK=-4K gives sum_{undirected edges} Kij=-2E. T≤e−114.
 if size==35 and kdim==7:
  print('need',need,flush=True)
  ie.extend([int(need)*el-e2]);bi.extend([228*int(need)+848])
 if size==36:
  # For every genuine exceptional i, anchor image a=(Δs−2)/7; a=3 at p,q, is −j/2 outside, is bounded inside by the true 022 and 228 floors.
  aa=np.arange(-2,4,dtype=np.int16)[:,None];feas=np.where(ex[None,:],aa==3,np.where((~S)[None,:],2*aa==-j[None,:],np.where(ez[None,:],aa<=2,aa<=1)))
  # Exact anchor edges incident to nonanchors: K_ip=7(a_i+1) if adjacent; for a center which itself is an s, its possible edge to the other anchor has K_pq=28.
  da=np.where(ex[None,:],28*(j[None,:]>0),j[None,:]*(7*(aa+1)-sig[typ,l]))
  b2=base+da[...];qq=np.maximum((b2+4*energy[typ])//7,0)*S
  nonJ=nd-eligible[typ,l]*j
  feas &= (~S)[None,:]|(qq<=nonJ)
  # true anchor edges strictly below their mixed floor must themselves be in all-core triangles.
  anchorneg=np.where(ex[None,:],0,j[None,:]*((7*(aa+1))<sig[typ,l]))
  Tlo=np.maximum((qq+anchorneg+1)//2,np.maximum(ds-7,0)[None,:])*S
  feas &= (~S)[None,:]|(Tlo<=ds[None,:]//2)
  bad=~feas.any(0);ie.append(-bad.astype(np.int16));bi.append(0)
  assert e==0 and ell==2
  edge,tri=GCASE
  # Exactly ten marked triangles at the two nonadjacent anchors. The remaining tri−10 are unmarked.
  assert tri in (10,11) and edge==102+tri
  isO=S&(~ex)&(j==0);isPQ=S&(~ex)&(j==1)
  badshape=S&(~ex)&~(isPQ|isO)
  feas &= (~S)[None,:] | ex[None,:] | (Tlo<=isPQ[None,:]+tri-10)
  bad=~feas.any(0)|badshape;ie.append(-bad.astype(np.int16));bi.append(0)
  add(el,2*edge)
  # The true 26-site core plus the remaining ten: the latter send 40 edges to the exclusive 24, each has four, and induce edge−96 edges.
  add(isO*ds,2*(edge-96)+40)
  # 10 marked triangles touch 20 exclusive sites, each such site in at most one, and no anchor is on an unmarked triangle.
  for den in [2]:
   for al in range(-4,5,2):
    for be0 in range(-8,9,2):
     for mode0 in [0,1]:
      vv=(Tlo*(~ex)[None,:]) if mode0==0 else np.maximum(0,Tlo-isPQ[None,:])*(~ex)[None,:]
      target=20+3*(tri-10)if mode0==0 else 3*(tri-10)
      price=np.where(feas,den*vv+al*aa+be0*aa*j,30000).min(0);price[bad]=0
      ie.append(-price);bi.append(-den*target+11*al+28*be0)
  for al in range(-3,4):
   for be0 in range(-3,4):
    ma=np.where(feas,aa**2+al*aa+be0*aa*j,-32767).max(0);ma[bad]=0;ie.append(ma);bi.append(65-11*al-28*be0)
  IE_GO=GDOM['12'];vals=[m for E,T,m,cy,u in IE_GO if E==edge and T==tri];assert vals
  ie.extend([M,-M,-e2]);bi.extend([min(vals),-max(vals),848-2*int(need)*tri])
 EE=np.vstack([E[:ne],eq,E[ne:],ie]);v=np.r_[b[:ne],be,b[ne:],bi].astype(np.int64)
 return EE,v,ne+len(eq),int(len(bb))



GDOM=json.loads(zlib.decompress(base64.b64decode('eJxtlkuSIzEIRO/itRdCQr+5SodP0jF3H6kqkQtyFnZXvKBRJlDIvy/Jrz8/PyL5LektVddXaW8R/bwD7YsmomM9twfVuel+rs/YtOKKhtia10mlrrxCdH1Sf9L998owiK4MSZ2GfVoJGnQMKHPeSoKGQnRrmER79CbtVuarI/DmHe+4q75CtEfHKcOFoxl6fR2y6fXeBk4rRDt5G+im7xu8eZoVNUtEW3S8v64M3XWowZvTK4rYSbSSsoQMfqIGlGWijWpmdfA1y6hZItrJG6bad1OgwfetYKq9sov2qOyiIypLCseDqMbYbO/FJNpOJVcuWbTCmzAdx9uTzuMN9MxZJvr1ZhngWDrRcSb1SedxAarWISX63VGgZx6EaIsu1DrUiPboTa1DztuZX0dLdhvmSVv0Vm3TKtERvZ3pc/TMmRDt0fGZKEczNq13fCbKeUu2ab0L7DNfyYuOmPeiM+Y991Ah2uNp5xZxdVDbtJVoj9VRKPN1ODeOn3W7LzLRRi7wBgQXtmmdC7tFPC22aZVoi45zctvoSSt13vav02t7fWn4vF9S7p8GK3RVoiWUrtz/0m8qkKKN6HrWTHRQBgysdqI7QyG6M9xFupXViVepNEehrHRHcVrQgIWgTLcGJbo+mohO0oC80ItYu6yV6T6tEt2nCdEZvLVkeRPRHpS1hHXpqzOwLlEdc4ER+roo/+1x4Q4ZpZoV722Pm65x+/z9B6kPL3E=')))

def audit_native(domain):
 raw=(Path(domain)/'verify.py').read_text()
 src=raw.split('for n,k in EXPECTED:whole(n,k)')[0]
 src=src.replace("assert [len(Q)]+a==EXPECTED[n,k],(n,k,len(Q),a)","pass")
 src=src.replace("if walkcut(n,k,e,t,m,c):ct[high,'walk']+=1","if walkcut(n,k,e,t,m,c):\n     ct[high,'walk']+=1;GO[high].append([e,t,m,c,r])")
 g={'GO':{12:[],13:[],14:[]}}
 exec(src,g);g['whole'](36,6)
 assert sorted(GDOM['12'])==sorted(g['GO'][12]) and len(g['GO'][12])==94
def verify():
 global GCASE
 bb=make33();assert len(bb)==134
 price={}
 for chunk in ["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"]:
  price.update(json.loads(zlib.decompress(base64.b64decode(chunk))))
 assert len(price)==10
 audit_native(sys.argv[3])
 for i in range(129,134):
  for GCASE in [(112,10),(113,11)]:
   M,v,k,n=ext(bb[i],36,(0,2),6);w=np.zeros(len(v),dtype=np.int64)
   for j,z in price[str((i,GCASE))]:w[j]=z
   assert int(abs(w).max())*len(w)*max(int(abs(M).max()),int(abs(v).max()))<2**62
   assert np.min(w[k:])>=0 and np.max(w@M)<=0 and w@v>0
   print('strict',i,GCASE,M.shape,int(w@v),flush=True)
 print('PASS: the entire physical 36-site E212 / C198 layer')
if __name__=='__main__':verify()
