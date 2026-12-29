"""Independent exact replay, Python standard library."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import json,runpy,sys,base64,hashlib
p=Path(__file__).resolve().parent; up=p.parent
if len(sys.argv)==4:az,b,s=map(Path,sys.argv[1:]);dat=az.read_bytes()
else:
 assert len(sys.argv)==1
 dat=base64.b64decode(b''.join((up/'2026-12-23-rank38-four-family-overlap-2986'/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 b=up/'2026-12-24-rank38-global-small-shelf-prices'/'verify.py';s=up/'2026-12-26-rank38-three-stock-whole-rank'/'check.py'
sb=s.read_bytes();assert hashlib.sha1(b'blob '+str(len(sb)).encode()+b'\0'+sb).hexdigest()in ('774e9d86cb7394b7669ea791def057302fb8ea4c','f3e566dcd77e807634d5f7d0c15bfb1946737f30')
r,k,ar,D,N,a,b,x,v,L,o=runpy.run_path(str(s))['replay'](dat,b.read_bytes(),None)
B=ar['G337'];g=ar['G121'];T=L[26]-4*g;FF=ar['G014']/2
k['B0']=B;k['b3']=b[3];k['b6']=b[6]
r['active']=2772*o-g-8*D;r['Dceil']=141*o-D;r['unused']=0*o
X=v[(16,24,32),0];Y=v[(22,24,26),0];V=v[(20,26,26),0]
r['EextraV']=9*g+48*T+V-a[5];r['allunitboxes']=1128*T-Y-V
M=sum(tr.count(16)*y for (tr,ii),y in v.items()if isinstance(tr,tuple))
Z0,Z1,Z2=[v[(16,28,28),ii]for ii in range(3)];t=v['c',10];H=ar['C028']/2;c4=v['c',4]
T0,T1=v[(20,24,28),1],v[(20,24,28),0];U0,U1=v[(22,22,28),1],v[(22,22,28),0]
# These are rows 9 and 38 (zero-based) of the published 103 Witt-multiplicity forms.
r['form/9,0,0']=5*T0+63*L[24]-6*(a[6]-X-Y)
r['form/38,0,0']=2*T0+360*L[24]-21*(a[6]-X-Y)
# 028: degree-five triangle-free core + isolated triangles, alpha<=7. Recompute
# every necessary lower endpoint independently from the degree-sum recurrence.
def chart():
 inf=999999;lo=[[inf]*45 for j in range(8)];lo[0][0]=0
 for aa in range(1,8):
  for n in range(45):
   if n<=aa:lo[aa][n]=0;continue
   rows=[(h,h*h+lo[aa-1][n-1-h])for h in range(min(5,aa,n-1)+1)if lo[aa-1][n-1-h]<inf]
   dp={0:0}
   for _ in range(n):
    nd={}
    for h,c in rows:
     for s,bv in dp.items():nd[s+h]=min(nd.get(s+h,inf),bv+c)
    dp=nd
   lo[aa][n]=min((s//2 for s,bv in dp.items()if s%2==0 and bv<=n*(s//2)),default=inf)
 return [(n,min(3*j+lo[7-j][n-3*j]for j in range(min(7,n//3)+1)))for n in range(43)]
ch=chart();assert [n for n,lo in ch if lo<=5*n//2]==list(range(26))
def ram(key):
 ii,c,d,j,bb=map(int,key.split('/')[1].split(','))
 for n,lo in ch:
  hi=min(comb(n,2),5*n//2,141)
  if lo<=hi:assert min(c*n+d*de+j*comb(n,2)+bb for de in (lo,hi))>=0
 ns,ds,ps,axes=((c4,Z1+2*Z2,T0+U0+Z1+2*Z2,H),(a[4]-c4,2*Z0+Z1,T1+U1+2*Z0+Z1,L[28]-H))[ii]
 return c*ns+d*ds+j*ps+bb*axes
def tur(n,s):
 assert 0<=s and (s or not n)
 if not s:return 0
 q,rem=divmod(n,s);return s*comb(q,2)+q*rem
# Types of ordinary centre: k crossing-12, n total, t11/t12 native.
tab=[]
for u in range(4):
 for e in range(10):
  n=u+e; rep=max(0,e-8)
  for t12 in range(1+int(u==1)):
   for t11 in range(1+min(4,e-2*rep)):
    t=t11+t12;ce=e-t11;cu=u-t12;s=4-t11;alpha=4+min(1,u)
    if (ce and not s)or(t==alpha and n!=t):continue
    qh,rem=divmod(ce,s) if s else (0,0)
    zm=qh*comb(s,2)+comb(rem,2)+min(ce,cu*s)
    qlo=max(tur(n-t,alpha-t),tur(ce,s)+comb(cu,2),rep+comb(cu,2))
    tab.append((u,n,t,rep+comb(u,2),qlo,zm,comb(n-t,2)))
size=2+len(tab)
r['Fano26/2']=T-2*FF+30*o
maxF=max(f for f in range(55)if all(29>=j*f-10*comb(j+1,2)for j in range(1,7)))
r['Fano26/3']=T-3*FF+60*o
r['a10']=12*D-a[10]
assert maxF==29

r['twoangle']=16*T;r['realangle']=F(66,5)*T;r['paid16']=0*o
exr={'twoangle':{0:-1,1:-1},'realangle':{1:-1},'paid16':{1:1},'form/9,0,0':{0:48},'form/38,0,0':{0:168}}
exk={}
for key,vec in [('m',a[10]),('m2',M),('t',v['c',10]),('t2',Z2),('d',D)]:
 k['local/'+key]=vec;exk['local/'+key]={}
for key,vec in [('wbmin',v[(16,20,36),0]),('zmax',-Z1),('pmax',Z0+Z2-M),('qhigh',Z0+Z1+Z2-M),('qlow',M-Z0-Z1-Z2)]:
 r['local/'+key]=vec;exr['local/'+key]={}
for i,(u,n,t,wm,ql,zm,pm)in enumerate(tab,2):
 for nm,val in [('m',n),('m2',comb(n,2)),('t',t),('t2',comb(t,2)),('d',1)]:exk['local/'+nm][i]=-val
 for nm,val in [('qlow',-ql),('qhigh',pm),('zmax',zm),('pmax',pm),('wbmin',-wm)]:exr['local/'+nm][i]=val
 exr['paid16'][i]=-comb(u,2);r['pop/'+str(i)]=0*o;exr['pop/'+str(i)]={i:1}
# H0: on each native 028, C(n,2)-d<=21+9d. Verify on the actual integer chart.
for n,lo in ch:
 hi=min(comb(n,2),5*n//2,141)
 if lo<=hi:assert comb(n,2)<=21+10*lo
r['H0']=21*H+9*(Z1+2*Z2)-T0-U0
r['triple/ex']=16*T
exr['triple/ex']={0:-1,1:-1}
for i,(u,*_)in enumerate(tab,2):
 if u==3:exr['triple/ex'][i]=-F(12,28)
from itertools import combinations
from functools import lru_cache
@lru_cache(None)
def profiles(u,n,t):
 e=n-u;rep=max(0,e-8);out=set()
 for tp in range(1+int(u==1)):
  te=t-tp
  if te<0 or te>min(e-2*rep,4):continue
  m=e-te;kk=u-tp
  def rec(rem,cap,parts):
   if rem:
    for a1 in range(1,min(cap,rem)+1):
     rec(rem-a1,a1,parts+(a1,))
    return
   if any(x>5-t for x in parts) or (5 in parts and (u!=1 or len(parts)>1 and t)):return
   zz=sum(comb(x,2)for x in parts)
   for ids in combinations(range(len(parts)),kk):
    aa=[x-int(i in ids)for i,x in enumerate(parts)]
    if any(x>4-te for x in aa):continue
    off=sum(parts[i]*parts[j] for i,j in combinations(ids,2))
    # repeated eleven (the e>=9 case): must put a repeated color at two (nonnull) different residue groups. 
    cand=[(i,j)for i,j in combinations(range(len(parts)),2)if aa[i] and aa[j]]
    if rep:
     if not cand:continue
     if not any(i in ids and j in ids for i,j in cand):off+=min(parts[i]*parts[j]for i,j in cand)
    out.add((zz,off))
  rec(n-t,5-t,())
 assert out,(u,n,t);return tuple(sorted(out))

beta=20
r['rectangle/20']=v[(16,20,36),0]+v[(16,22,34),0]-beta*Z1
exr['rectangle/20']={i:max(beta*z-h for z,h in profiles(u,n,t)) for i,(u,n,t,*_) in enumerate(tab,2)}
z=json.loads((p/'price.json').read_text());q=F(z['value']);acc=q*o;aux=[F(0)]*size;ids=set()
for tag,key,coeff in z['rows']:
 w=F(coeff);assert (tag,key)not in ids and w;ids.add((tag,key))
 if tag=='i':
  assert w>0
  if key not in r:
   assert key.startswith('RamSplit/');r[key]=ram(key)
  acc+=w*r[key];ex=exr.get(key,{})
 else:assert tag=='e';acc+=w*k[key];ex=exk.get(key,{})
 for i,vv in ex.items():aux[i]+=w*vv
assert len(ids)==310 and len(acc)==221 and acc==T and not any(aux) and q==F(318634125350843036518413101071512999777411,9886936367731327187909365719179145931504) and q>32
print('PASS 310 nonzero terms, 221 original +',size,'actual auxiliary coordinates. T<=33 implies T>=',q,'>32; hence T>=33.')
