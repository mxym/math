from pathlib import Path
import sys
from hashlib import sha256
from tempfile import TemporaryDirectory
from subprocess import run
from math import comb
from itertools import zip_longest
if not __debug__:raise RuntimeError('enable assertions')
p=Path(__file__).resolve().parent;sys.path.insert(0,str(p))
from local import check
check()
if sys.argv[1:]:
 base,extra=map(Path,sys.argv[1:3]);del sys.argv[1:3]
else:base,extra=(p.parent/n for n in ('2027-01-02-ordinary-directed-675','2027-01-01-ordinary-missed-arrow-660'))
src=(base/'verify.py').read_text();assert sha256(src.encode()).hexdigest()=='d72520157eabbeaacc26b5e8641dd92a75fd693464b19933f66302118b634e23'
assert sha256((base/'smalltips.inc').read_bytes()).hexdigest()=='e9ed4f1ec38cb37fa385e2f93f878093d71353f22ea829df20846b63344380ad'
prefix=src.index('with TemporaryDirectory()as td:\n vals=ver(Path(td))');data0={'__file__':str(base/'verify.py')};exec(compile(src[:prefix],str(base/'verify.py'),'exec'),data0)
globals().update({k:data0[k]for k in ['add','rate','L','H','compile','physical','record','tip','S','cen','ws','file','DEN','KM','BASE']})
add('hot1',0,0,L[1],{9:L[1][9]+4000000,8:max(0,L[1][8]-5000000)})
add('hot7',0,0,L[0],{5:L[0][5]+10000000})
B1=[(23,11,11,12,19,10553),(23,11,12,12,68,343667),(23,11,12,12,69,59304)]
# (e,n,Dcut,weights,rho,eb,single,dd,fees,graph,nb,cap); fees are nonnegative.
rows=[
(0,0,138,{'zero':603758,'hot0':396242},-178613,0,0,81988,[(22,12,7,10,0,91443),(23,11,11,12,19,89688),(23,11,12,12,68,106894),(23,11,12,12,69,262174),(23,12,11,11,68,408511)],[],0,0),
(0,0,139,{'zero':547573,'hot7':452427},-166573,0,0,12753,[(22,12,7,10,0,36341),(23,11,11,12,19,84680),(23,11,11,12,69,49641),(23,11,12,12,68,88640),(23,11,12,12,69,119919),(23,12,11,11,68,235167)],[],0,0),
(0,0,140,{'zero':323611,'hot7':676389},-150688,0,0,-496256,[(23,11,11,12,19,109500),(23,11,12,12,68,103093),(23,11,12,12,69,177546),(23,12,11,11,68,191876)],[],0,0),
(0,1,0,{'zero':319677,'hot1':680323},-114579,0,2857002,0,B1,[(0,1,383842)],4,1),
(0,2,0,{'zero':319677,'hot1':680323},-114579,0,2857002,0,B1,[(0,1,383842)],6,2),
(1,2,0,{'e4':270000,'d4':730000},2000,0,0,0,[],[(1,1,272552),(1,2,92448)],4,14),
(1,8,0,{'d3':344194,'e4':147983,'d4':507823},50574,338700,-779628,0,[],[(1,8,342179)],0,0),
]
def score(key,fees,graph):
 m,k,j,s,z,O,b,pi=key;u=14-k;d=u-b;w0=7-k+j;w=min(w0,d//2);v=comb(d,2)-w
 B=comb(u,2)-w0;U=84-2*m-s;R=U-B;G=comb(k,2)-j-m-s;lo=max(0,2*z-G)
 ca=min(12,k-1,m);cb=min(12,k,m,24-m);cap=max(ca,cb)if w0 else ca
 Lc=max(0,min(12,z,G+2*(d-1)+10*(w>0)))
 I=min(d*Lc,4*z,z+2*v+12*w+min(G,v),2*z+min(B,comb(d,2)))
 out=min(2*m,m+R,ca*(u-2*w0)+cb*2*w0,I+m-2*z+R,m+R-z+2*v+12*w)
 c=d if Lc<=1 else min(d,(d*Lc-lo)//(Lc-1));assert c>=0
 ans=sum(fee*max(0,e+n-U-b-c) for e,n,fee in graph)
 mult=2 if k==14 and s>=39 else 1
 h19=mult*(19<=m<=22 and s>=38+(k>=13 or m>=22))
 h20=mult*(20<=m<=22 and s>=39+(k>=13))
 h21=h19*(m==21 and s>=40+(k>=13)+(k==14))
 for mm,x,y,top,t,fee in fees:
  mark=m>=mm and d==1 and b==0 and O>=x and lo>=y and Lc<=top
  rec=min(d,I//x)if Lc>=x else 0
  if cap<y:rec=0
  elif y:rec=min(rec,out//y)
  if cap>top:rec=min(rec,(u*cap-O)//(cap-top))
  X=max(x,lo-(d-1)*Lc);V=max(y,O-(u-1)*cap);g=m+mm+X+V
  if X>12 or V>top or g>=70:rec=0
  if t==19:H,paid=h19,g>=67
  elif t==68:H,paid=h20,g>=68
  elif t==69:H,paid=h21,g>=69
  else:assert t==0;H,paid=0,False
  hmin={19:19,68:20,69:21,0:22}[t]
  factor=1 if x>top or 46+2*top<48+hmin else 2
  assert fee>=0 and rec>=0
  ans+=fee*(int(mark)-(0 if paid else rec)-factor*H)
 return ans
def rowscheck(td,tipdat):
 exe=compile(td,'star',physical(record(S)))
 for name in set(nm for r in rows for nm in r[3]):
  e,alpha,r=rate[name]
  with (td/name).open('wb')as f:run([str(exe)],input=tipdat+' '.join(map(str,[alpha]+r)).encode()+b'\n',stdout=f,check=True)
 vals=[]
 for e,n,ds,cw,rho,eb,sing,dd,fees,graph,nb,cap in rows:
  assert sum(cw.values())==DEN and all(v>=0 for v in cw.values())
  cf=0
  for name,wt in cw.items():
   ee,al,r=rate[name];assert ee==e;cf+=wt*(14*e*(r[4]+al)+nb*r[6]-cap*r[7])
  files=[(td/name).open('rb')for name in cw]
  low=None;count=0
  for fs in zip_longest(*files):
   assert None not in fs
   a=[list(map(int,x.split()))for x in fs];key=a[0][:-1];assert all(x[:-1]==key for x in a)
   m,k,j,s,z,O,b,pi=key
   if not n and m==1:continue
   co=sum(wt*(v[-1]+rate[nm][2][3]*(m%2==0)-360000*(23-m))for (nm,wt),v in zip(cw.items(),a))
   co+=KM*(rho*(2*z-m+pi)+eb*b+sing*(m==1)+dd*m+score(key,fees,graph))
   count+=1;low=co if low is None else min(low,co)
  for f in files:f.close()
  cf-=KM*(eb*14*e+sing*n+dd*16*ds+sum(11*n0*fee for e0,n0,fee in graph))
  val=BASE+cen((99-e)*low+cf,40000*DEN);vals.append(val);print('star',e,n,ds,count,low,val,flush=True)
 return vals
def three(td,tipdat):
 # Regenerate the original 660 proof's witness charge at exactly the non-single odd multiplicities.
 s=file(extra/'price.cpp','3c4688c99ce594081264bae5068f61138f235acf7846d31c5a63744d29693c16')
 needle='if(m==1&&(k!=4';assert s.count(needle)==1
 s=s.replace(needle,'if(m==1 || m%2==0)continue;\n        '+needle)
 r=next(x for x in ws(extra/'weights.txt','d336556b3754d8554813eeba2bc1da13c361a2a0271f995bf64024075899c5ec') if x[0]==6)
 q=-161362390
 v=list(map(int,run([str(compile(td,'odd',s))],input=tipdat+' '.join(map(str,r)).encode()+b'\n',stdout=-1,check=True).stdout.split()))
 assert v==[6,-133433811] and (r[3],r[4],r[6],r[7])==(0,6192381,106799524,0)
 z=[BASE+cen(96*q+30*r[4]+4*r[6]+3*(v[1]-q),40000),
    BASE+cen(96*q+30*r[4]+6*r[6],40000)]
 print('three empties, one/multiple singles',v,z,flush=True)
 return z
with TemporaryDirectory()as td:
 td=Path(td);a=run([str(compile(td,'tip',tip))],stdout=-1,check=True).stdout;assert len(a.splitlines())==2523
 tipdat=b'2523\n'+a+b'\n';vals=rowscheck(td,tipdat)+three(td,tipdat)
r=next(x for x in H if x[0]==12)
vals+=[BASE+cen(97*(-156901200)+7*r[3]+24*r[4]+B*r[6]-A*r[7],40000)for B,A in ((4,21),(5,8))]
vals += [1985188,2000545,1995272,2012461,2062417,2032657,2066320,1989412,1984092]
K=min(vals)
cor=lambda f:292*(comb(f,2)+3*f-min(comb(f,2),28 if f==25 else 3*f//2))-18600*f
v=K+min(map(cor,range(26)));v24=K+min(map(cor,range(25)))
assert K>=1983002 and v>675*2399
print('PASS: K>=',K,'RHS',v,'at F<=24',v24,'; rank38 T+13N>=676',flush=True)
