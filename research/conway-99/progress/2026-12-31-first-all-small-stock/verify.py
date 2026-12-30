"""Cold integer replay. No optimizer, graph candidate or precomputed LP cone."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,sys,math
P=Path(__file__).resolve().parent
if len(sys.argv)==7:
 upstream=Path(sys.argv[1]);ext=sys.argv[2:]
else:
 assert len(sys.argv)==1
 upstream=P.parent/'2026-12-30-first-native-hoffman-dichotomy'/'verify.py';ext=[]
s=upstream.read_bytes();assert hashlib.sha1(b'blob '+str(len(s)).encode()+b'\0'+s).hexdigest()=='3a67a3bc60f02ab28af4818cbef5b99556ba2bbf'
s=s.decode().split("cuts={'dkl_J'")[0]
i=s.index('raw=gzip.decompress(base64.b64decode(');j=s.index('W=324*N+2*sum',i)
s=s[:i]+s[j:] # only skip opening that paper's unrelated stored dual-certificate dump
save=sys.argv;sys.argv=[str(upstream),*ext];en={'__file__':str(upstream),'__name__':'__main__'}
exec(compile(s,str(upstream),'exec'),en);sys.argv=save
R={str(k):v for k,v in en['R'].items()};K={str(k):v for k,v in en['K'].items()}
D,N,a,b,x,v,o,J,g,W,ta=[en[k]for k in ('D','N','a','b','x','v','o','J','g','W','targets')]
# Unlike the no-226 theorem, explicitly discard all clean-226 absence assumptions.
from itertools import combinations, product
from math import comb
canon=en['canonical']
ids={(ty,s,tuple(code)):i for i,row in enumerate(en['atlas'])if isinstance(row,list)for ty,s,code in [row]}
masks=[set(),{(0,1)},{(0,1),(1,2)},set(combinations(range(3),2))]
def missing(q,n,v,E):
 # Only conclusions from explicit integral shifts on the sites of this very mark.
 for k in product(range(-2,3),repeat=len(v)):
  ij=list(combinations(range(len(v)),2))
  a=q+sum(k)
  b0=n+sum(23*x*x+2*x*(7*y+2*q)for x,y in zip(k,v))+2*sum(k[i]*k[j]*(2-7*int((i,j)in E))for i,j in ij)
  z=[v[i]+3*k[i]-sum(k[j]for j in range(len(v))if tuple(sorted([i,j]))in E)for i in range(len(v))]
  for t in (-1,0,1):
   c=a-9*t;b=b0-22*a*t+99*t*t;zz=[w+t for w in z]
   if b-sum(w*w for w in zz)<abs(-11*c-sum(zz))or (abs(c)==1 and b<21) or (c==0 and 0<b<14):return True
 return False
holes=set()

from itertools import permutations
def typ(v,E):
 cs=[]
 for p in permutations(range(len(v))):
  w=tuple(v[i]for i in p);f=tuple(tuple(sorted((p[i],p[j])))in E for i,j in combinations(range(len(v)),2));cs.append((w,f))
 w,f=min(cs);return ''.join('p' if z==2 else 'n' for z in w)+'/'+''.join(str(int(z))for z in f)
def count(q,n,kzz):
 if kzz=='mass':js=0
 else:js=len(kzz.split('/')[0])
 edges=([(0,1 if js==0 else 99)]if js<=1 else enumerate([4158,693]if js==2 else [98406,49896,8316,231]))
 row=0*o
 for i,fac in edges:
  E=masks[i];ct=i if js<3 else 'T'+str(i)
  words=product(range(-3,4),repeat=2)if not js else product((-2,2),range(-3,4))if js==1 else product((-2,2),repeat=js)
  for zz in words:
   if js and typ(zz[:js],E)!=kzz:continue
   code=tuple(canon(q,n,E,zz));j=ids.get((ct,'C',code))
   if j is not None:row+=fac*R['atom%d'%j]
   else:assert missing(q,n,zz,E)
 return row
import ast
from collections import Counter
from itertools import combinations,product
from functools import lru_cache
from math import comb

L20,L22,L24=[en['L'][i] for i in (20,22,24)]
ar=en["ar"]
Fano=ar['G014']/2
Uv=v[(22,22,28),1];Uu=v[(22,22,28),0];G=2*(Uv+Uu)
V=v[(20,22,30),0];V32=v[(20,20,32),0]
vv20=([0,0,0,0,0,0,0,0,0,0,0,7,11,15,19,35,61,76,96,108,120],[0,0,1,3,6,10,15,21,26,33,41,49,58,53,61,70,78,87,97,108,120])
@lru_cache(None)
def shapes(nm):
 rr=[]
 for A in range(3):
  for B in range(3):
   vs=(2,)*A+(-2,)*B
   for bit in product((0,1),repeat=comb(A+B,2)):
    E={p for z,p in zip(bit,combinations(range(A+B),2))if z};cross={(p,q)for p in range(A)for q in range(A,A+B)}
    if nm=='137':
     if not E<=cross:continue
     if A==2 and any(not any((i,j)in E for i in range(A))for j in range(A,A+B)):continue
     if B==2 and (any(not any((i,j)in E for j in range(A,A+B))for i in range(A))or len(E)<2*A-1):continue
    elif nm=='236':
     if B>1:continue
     if A==2 and (B!=1 or len(E)!=3):continue
     if A==1 and B==1 and not E:continue
    elif nm=='028':
     if A>1 or B>1 or A==B==1 and not E:continue
    elif nm=='339':
     if A+B>1:continue
    elif nm=='446':
     if A or B>1:continue
    else:raise AssertionError(nm)
    rr.append((vs,E))
 if nm=='137':rr.append(((-3,),set()))
 return rr
def sub(v,E,l):
 h=Counter(mass=1)
 for j in range(1,4):
  for I in combinations([i for i in range(len(v))if abs(v[i])==2],j):
   H0={(u,w)for u,w in combinations(range(j),2)if(I[u],I[w])in E};h[typ([v[i]for i in I],H0)]+=1
 return sum(h[k]*a for k,a in l.items())
@lru_cache(None)
def fieldflags(q,n,kind,word):
 E=masks[kind];j=ids.get((kind if len(word)==2 else 'T'+str(kind),'C',tuple(canon(q,n,E,word))))
 if j is None:
  assert missing(q,n,word,E),(q,n,E,word);return 0*o
 return R['atom'+str(j)]
def starprice(nm,t,signed):
 q,n=int(nm[0]),int(nm[1:]); zs=sorted({-1,0,1}|{v for pat,E in shapes(nm)for v in pat})
 zset=set()
 for pat,E in shapes(nm):
  m=len(pat);Nplus=(n-11*q)//2-sum(v*(v+1)//2 for v in pat);Nminus=(n+11*q)//2-sum(v*(v-1)//2 for v in pat);Nzero=99-Nplus-Nminus-m
  for root in range(-3,m):
   rv=(-1,0,1)[root+3]if root<0 else pat[root]
   if rv!=t or root<0 and {-1:Nminus,0:Nzero,1:Nplus}[rv]<=0:continue
   for msk in range(1<<m):
    S={i for i in range(m)if msk>>i&1}
    if root>=0 and S!={i for i in range(m)if tuple(sorted((root,i)))in E}:continue
    if any(sum(tuple(sorted((i,j)))in E for j in S if i!=j)>1 for i in S):continue
    if root<0 and any(1+sum(tuple(sorted((i,a)))in E and tuple(sorted((i,b)))in E for i in range(m)if i!=a and i!=b)>2-int((a,b)in E) for a,b in combinations(sorted(S),2)):continue
    for pos in range(15-len(S)):
     neg=pos+sum(pat[i]for i in S)+2*q+4*t;zero=14-pos-neg-len(S)
     if not (pos<=Nplus-int(t==1) and 0<=neg<=Nminus-int(t==-1) and 0<=zero<=Nzero-int(t==0)):continue
     ct=Counter(pat[i]for i in S);ct.update({1:pos,-1:neg,0:zero});zset.add(tuple(ct[z]for z in zs))
 weights={tuple(map(int,k.split(',')))if k else():u for k,u in signed.items()}
 assert all(sum(c*(1 if not w else C[zs.index(w[0])] if len(w)==1 else C[zs.index(w[0])]*(C[zs.index(w[1])]-int(w[0]==w[1])))for w,c in weights.items())>=0 for C in zset)
 row=0*o
 for w,c in weights.items():
  if not w:f0=99*sum(fieldflags(q,n,0,(t,j))for j in zs)
  elif len(w)==1:f0=1386*fieldflags(q,n,1,(t,w[0]))
  else:f0=16632*fieldflags(q,n,2,(w[0],t,w[1]))+1386*fieldflags(q,n,3,(w[0],t,w[1]))
  row+=c*f0
 return row
target=ar['G016']+ar['G020']+ar['G024']+ar['G226']
L16=ar['G016']/2
Fano=ar['G014']/2;Snn=344*(ar['W123']-ar['C123'])-7*ar['G014'];S0=ar['C123']-99*o;H=ar['C028']/2
E0=693*R['atom770'];HB=6*S0-E0
T0,T1=v[(20,24,28),1],v[(20,24,28),0];T=T0+T1
Z=[v[(16,28,28),i]for i in range(3)];z0=Z[1]+2*Z[2];z1=2*Z[0]+Z[1];Zsum=sum(Z)
Wb=v[(16,22,34),0];P36=v[(16,20,36),0];X32=v[(16,24,32),0]
upper=3*a[7]+10*Uv+36*Snn+252*Fano-G
def tur(n,k):q,r=divmod(n,k);return comb(n,2)-k*comb(q,2)-q*r
def orthpts(xh):
 pts=[]
 for n in range(11):
  for r in range(min(n//2,xh,4)+1):
   if n-r>9:continue
   k=tur(n,4)-int(sum((n+i)//4>=2 for i in range(4))>=3)
   if n>=5:k=max(k,10+min(3*(n-5)+r,4*(n-5))+tur(n-5,4))
   pts.append((n,r,k))
 return pts
tot=0;out={}
for path in sorted(P.glob('case-*.json')):
 dd=json.loads(path.read_text());bound,dl,dh,xl,xh,yl,yh=box=tuple(dd['domain'])
 rr=dict(R);kk=dict(K)
 for key in ['Fano10','fan_general','fan_atmost_one','pure-seven-mutual','g_single','neg022census','native137flow','native-unit-028/c4','native-unit-028/U0','native-unit-028/c4U0']:rr.pop(key,None)
 for key in ['actual226zero','c226hat','c226mate','conditionalZero','Jzero','no_angle6','no_angle8','no_angle10','noD','noDDD','noDmix','S0','Snn','F']:kk.pop(key,None)
 if yh==0:
  kk['ZG024']=ar['G024'];kk['no_angle6']=a[6];rr['g_single']=1386*o-g
 if xh==0:
  kk['ZG020']=ar['G020'];kk['no_angle8']=a[8]
 if yh==xh==0:rr['Fano1']=o-Fano
 for key,L,lo,hi in [('d',L16,dl,dh),('x',L20,xl,xh),('y',L24,yl,yh)]:
  rr['sm/'+key+'l']=L-lo*o;rr['sm/'+key+'h']=hi*o-L
 rr['sm/DXY']=bound*o-L16-L20-L24
 rr['sm/DX']=dh*L20-P36;rr['sm/XD']=xh*L16-P36
 rr['sm/XX']=max(0,xh-1)*L20-2*V32;rr['sm/XY']=xh*L24-T
 rr['sm/fano']=max(j for j in range(55)if j*(j-1)<=2*min(xh+yh,bound-dl))*o-Fano
 rr['ordinary/ten']=10*L16-a[10]
 if xh<=1:
  rr['16/off20']=9*L16+P36-a[10]
  rr['16/lin8']=36*L16+8*P36-Wb-Zsum
  rr['16/full44']=(44 if xh else 36)*L16-Wb-Zsum
 if xh==0:
  rr['9per016']=9*L16-a[10]
  rr['36per016']=36*L16-Wb-Zsum
 rr['small022']=upper+min(26,15+min(dh+xh,bound-yl))*(Wb+V)+12*(T1+z1)
 rr['all028/unit']=3*H+12*HB+3*T0+9*z0-Uv
 rr['all028/mom']=en['v']['c',4]+9*HB+2*T0+8*z0-Uv
 rr['all028/count2']=3*H+3*HB+T0+z0-en['v']['c',4]
 mmax=max(k for k in range(21)if vv20[0][k]<=max(0,xh-1));cap=yh;pt20=[]
 for m in range(mmax+cap+1):
  for e in range(min(cap,comb(m,2))+1):
   if comb(m,2)-tur(m,mmax)>e:continue
   n=max(0,m-e)
   if n>mmax:continue
   lo=vv20[0][n];hi=min(max(0,xh-1),comb(m,2)-e,vv20[1][n]+comb(m,2)-comb(n,2)-e)
   for s in range(lo,hi+1):pt20.append((m,s,e,comb(m,2)-e-s))
 cap=min(dh+xh,bound-yl);pt24=[]
 for m in range(6+cap):
  for e in range(min(cap,comb(m,2))+1):
   if comb(m,2)-tur(m,5)<=e and 2*(comb(m,2)-e)<=max(0,yh-1):pt24.append((m,e))
 op=orthpts(xh);acc=0*o
 for ty,k,c in dd['price']['rows']:
  if k in dd['shapes']:
   nm=k.split('/')[1];q,n=int(nm[0]),int(nm[1:]);ll=dd['shapes'][k]
   assert all((sub(vv,EE,ll)==0 if ty=='e' else sub(vv,EE,ll)>=0)for vv,EE in shapes(nm))
   (rr if ty=='i'else kk)[k]=sum(f*count(q,n,word)for word,f in ll.items())
  if k in dd['stars']:
   nm,idx=k.split('/')[-1].split('_');rr[k]=starprice(nm,int(idx),dd['stars'][k])
  if k.startswith('empty_box'):
   tr,i=ast.literal_eval(k[9:]);assert (xh==0 and 20 in tr)or(yh==0 and 24 in tr)
   kk[k]=v[tr,i]
  if k.startswith('Fano-all/'):
   j=int(k.split('/')[-1]);rr[k]=ar['G020']+ar['G024']+j*(j+1)*o-2*j*Fano
  if k.startswith('all022/tan'):
   j=int(k[10:]);rr[k]=G+V+Wb-j*a[7]+comb(j+1,2)*L22
  if k.startswith('sm/20'):
   w=ast.literal_eval(k[5:]);rr[k]=max(sum(a*b for a,b in zip(w,z))for z in pt20)*L20-sum(s*t for s,t in zip(w,(a[8],2*V32,T,V+P36)))
  if k.startswith('sm/24'):
   k0=int(k[5:]);rr[k]=max(m+k0*e for m,e in pt24)*L24-a[6]-k0*(T+X32)
  if k.startswith('sm/orth16/'):
   an,rn=ast.literal_eval(k[10:]);rr[k]=max(2*z-an*n-rn*r for n,r,z in op)*L16+an*a[10]+rn*P36-2*Zsum
  w=F(c);assert w and (ty=='e'or ty=='i'and w>0)
  acc+=w*(kk if ty=='e'else rr)[k]
 val=F(dd['price']['floor']);assert target-acc==val*o
 out[box]=math.ceil(val);tot+=len(dd['price']['rows'])
 print('PASS',box,'>=',out[box],len(dd['price']['rows']))
assert out[(7,0,5,0,7,0,7)]>=110 and out[(7,6,7,0,1,0,1)]>=54
assert out[(7,0,3,0,7,0,7)]>=251 and out[(7,6,6,1,1,0,0)]>=61
assert out[(8,8,8,0,0,0,0)]>=35
assert all(max((u for (b,dl,dh,xl,xh,yl,yh),u in out.items()if d+x+y<=b and dl<=d<=dh and xl<=x<=xh and yl<=y<=yh),default=0)>=54 for d in range(8)for x in range(8-d)for y in range(8-d-x))
print('COMPLETE',len(out),'domains',tot,'nonzero rational terms; S<=7 forces G226>=40; all first-entry graphs have 2S+G226>=16')
