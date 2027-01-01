"""Rebuild local rates from original sources, then take only integer minima."""
from pathlib import Path
from subprocess import run
from hashlib import sha256
from itertools import zip_longest
from tempfile import TemporaryDirectory
from math import comb
import sys,os
if not __debug__:raise RuntimeError('enable assertions')
p=Path(__file__).resolve().parent
def file(path,sha):
 d=path.read_bytes();assert sha256(d).hexdigest()==sha;return d.decode()
dirs=list(map(Path,sys.argv[1:])) if sys.argv[1:] else [p.parent/n for n in ('2027-01-01-ordinary-star-restrictions-661','2027-01-01-ordinary-matching-price-663','2027-01-01-ordinary-two-way-price-546','2027-01-01-ordinary-two-way-657')]
a,b,t,e2=dirs
S=file(b/'price.cpp','7a1623472e52f69bfd7a73869b793751928b9fb388e49d00f296a2f9c5f798cc')
tip=file(t/'tip.cpp','d58d5851502772ad1561d71cbb5e4e5ec10d81c326ef39eadde2642bf6a2d54d')
def ws(p,s):return [list(map(int,l.split()))for l in file(p,s).splitlines()]
A=ws(a/'weights.txt','f41abd946b609df5c962d528f17d7d3394b82f6236a687925d09a78a91a5e2f0')
L=ws(b/'weights.txt','b1d75e2a8cf468ec9a4da1ccd86fa9b899dc065a89447bf813eb8e136f49b15a')
H=ws(e2/'weights.txt','23fc253a093fbcb39d328e0d10735a44714e71837cc368f62fb383c05ac92eb5')
cen=lambda n,d:-((-n)//d)
def replace(s,a,b,num=1):
 assert s.count(a)==num,a
 return s.replace(a,b)
def record(s):
 s=replace(s,'ll weighted=INF;', 'map<array<int,8>,ll> seen; auto record=[&](array<int,8> key,ll val){auto it=seen.find(key); if(it==seen.end())seen.emplace(key,val);else it->second=min(it->second,val);};')
 s=replace(s,'weighted=min(weighted,','record(array<int,8>{m,k,j,s,z,O,b,pi},',2)
 s=replace(s,'cout<<branch<<" "<<weighted<<endl;','for(auto &item:seen){for(auto h:item.first)cout<<h<<" ";cout<<item.second<<"\\n";}')
 s=replace(s,'ll W[13][13];','ll W[13][13],alphaInput;')
 s=replace(s,'ll alpha=branch<3?0:(branch==3?20700000:2700000);','ll alpha=alphaInput;')
 return replace(s,'while(cin>>branch>>c','while(cin>>alphaInput>>branch>>c')
def compile(td,n,source):
 f=td/(n+'.cpp');f.write_text(source);exe=td/n;run([os.environ.get('CXX','g++'),'-std=c++17','-O3',str(f),'-o',str(exe)],check=True);return exe
# All rate fields may be varied as in their published homogeneous inequalities.
rate={}
def add(name,e,alpha,v,steps={}):
 r=v[:];r[0]=4 if e else 1
 for i,w in steps.items():r[i]=w
 rate[name]=(e,alpha,r)
add('a0',0,0,A[0]);add('a2',0,0,A[2]);add('zero',0,0,[0]*88)
add('w0',0,0,L[0],{10+66+j:0 for j in range(6,12)})
for i in [0,2]:add('hot'+str(i),0,0,L[i],{9:L[i][9]+4000000,8:max(0,L[i][8]-5000000)})
add('c3',1,20700000,L[3]);add('d3',1,5000000,L[3],{7:0})
add('c4',1,2700000,L[4]);add('d4',1,5000000,L[4],{7:0});add('e4',1,0,L[4],{7:0})
# coefficients following the convex combination use units of 1/1000 for K
# Each star band is (minimum m, minimum outward, minimum inward, maximum inward, charge type).
rows=[
(0,0,0,{'a0':274873,'w0':402322,'zero':61146,'hot0':261659},(-23384,0,0,0),[(22,12,7,12,0,75677),(23,11,11,12,19,51166),(23,11,12,12,20,32288)]),
(0,1,0,{'a2':649700,'zero':73801,'hot2':276499},(-26898,0,728079,0),[(22,11,9,12,0,6888),(22,12,9,12,0,21059),(23,11,11,12,19,83005)]),
(0,2,136,{'a2':570629,'zero':113142,'hot2':316229},(-36254,0,2418130,80626),[(22,12,7,12,0,21742),(23,11,11,12,19,73285)]),
(0,2,137,{'a2':750006,'zero':23894,'hot2':226100},(-15030,0,-2089579,-133375),[(22,11,9,12,0,36357),(22,12,4,12,0,20194),(23,11,11,12,19,105702)]),
(1,0,0,{'c3':107766,'d3':235254,'d4':656980},(-58171,-632128,0,0),[(22,11,12,12,19,143878),(22,12,10,12,0,145309),(23,11,12,12,20,95778),(23,12,10,12,19,74496),(23,12,12,12,20,42846)]),
(1,1,0,{'c4':1000000},(-56271,-416255,4775349,0),[(22,11,12,12,19,219000),(22,12,8,12,0,30745),(23,12,10,12,19,98740)]),
(1,2,0,{'c4':862380,'e4':19305,'d4':118315},(2000,0,0,0),[]),
]
DEN=10**6;KM=40*DEN;BASE=2354099
def physical(s):
 s=replace(s,'void check(int branch,',(p/'smalltips.inc').read_text()+'\nvoid check(int branch,')
 s=replace(s,'int z=0;\n    map<','static map<pair<int,int>,Small> exact;\n    int z=0;\n    map<')
 start='I=min(I,d*L);'
 extra='''int iA=L,iB=L;
                     if(!b && 1<=d && d<=3){auto ix=make_pair(d,w);auto it=exact.find(ix);if(it==exact.end())it=exact.try_emplace(ix,d,w).first;
                     auto q=it->second.a[G][z];if(q[3]<0)continue;I=min(I,q[3]);
                     L=min(L,*max_element(q,q+d));iA=min(L,q[d-1]);iB=min(L,q[0]);}
                     '''
 assert s.count(start)==1;s=s.replace(start,extra+start)
 st='out=min(out,opt(T,cap,L,d,a,I)+c*(O-a));'
 rep='''{if(!b && d==3 && w==1){
                      auto &S=tables[{cb,iB}], &Q=tables[{ca,iA}];for(int ax=max(0,a-2*cb);ax<=min(ca,a);++ax)
                      for(int ix=max(0,I-2*iB);ix<=min(iA,I);ix++)out=min(out,W[ax][ix]+opt(S,cb,iB,2,a-ax,I-ix));
                     }else out=min(out,opt(T,cap,L,d,a,I)+c*(O-a));}'''
 # if allocations are impossible, sum caps either for input or output (with min on total upper bound)
 s=s.replace('I=min(I,d*L);','I=min(I,d*L);if(!b && d==3 && w==1)I=min(I,iA+2*iB);')
 s=replace(s,st,rep).replace('assert(out<INF);','if(out>=INF)continue;')
 return s
def score(key,terms):
 m,k,j,s,z,O,b,pi=key;u=14-k;w0=7-k+j;d=u-b;w=min(w0,d//2);v=comb(d,2)-w
 B=comb(u,2)-w0;R=84-2*m-s-B;G=comb(k,2)-j-m-s
 ca=min(12,k-1,m);cb=min(12,k,m,24-m);cap=max(ca,cb) if w0 else ca
 L=max(0,min(12,z,G+2*(d-1)+10*(w>0)))
 I=min(d*L,4*z,z+2*v+12*w+min(G,v),2*z+min(B,comb(d,2)))
 out=min(2*m,m+R,ca*(u-2*w0)+cb*2*w0,I+m-2*z+R,m+R-z+2*v+12*w)
 mult=4 if k==14 and s>=39 else 1
 h19=mult*(19<=m<=22 and s>=38+(k>=13 or m>=22))
 h20=mult*(20<=m<=22 and s>=39+(k>=13))
 ans=0
 for mm,x,y,top,T,fee in terms:
  mark=(m>=mm and d==1 and b==0 and O>=x and 2*z-G>=y and L<=top)
  rec=min(d,I//x) if L>=x else 0
  if cap<y:rec=0
  elif y:rec=min(rec,out//y)
  if cap>top:rec=min(rec,(u*cap-O)//(cap-top))
  if T==19:paid=(m+mm+x+y>=67);H=h19
  elif T==20:paid=(mm+x>=34 and m+y>=34);H=h20
  else:assert T==0;paid=False;H=0
  assert rec>=0 and fee>=0
  ans+=fee*(int(mark)-(0 if paid else rec)-2*H)
 return ans
def ver(td):
 working=physical(record(S))
 exe=compile(td,'star',working)
 data=run([str(compile(td,'tip',tip))],stdout=-1,check=True).stdout
 assert len(data.splitlines())==2523;data=b'2523\n'+data+b'\n'
 for name,(e,alpha,r) in rate.items():
  with (td/name).open('wb')as f:run([str(exe)],input=data+' '.join(map(str,[alpha]+r)).encode()+b'\n',stdout=f,check=True)
 vals=[]
 for e,n,ds,cw,(rho,eb,sing,dd),fees in rows:
  assert sum(cw.values())==DEN
  nb=0 if not n else (6 if n==2 and not e else 4)
  cap=[0,21,14][n] if e else n
  cf=0
  for name,wt in cw.items():
   ee,al,r=rate[name];assert ee==e
   cf+=wt*(14*e*(r[4]+al)+nb*r[6]-cap*r[7])
  low=None;count=0
  files=[(td/name).open('rb')for name in cw]
  for data0 in zip_longest(*files):
   assert None not in data0
   fields=[list(map(int,x.split()))for x in data0];key=fields[0][:-1];assert all(x[:-1]==key for x in fields)
   m,k,j,s,z,O,b,pi=key
   if n==0 and m==1:continue
   co=sum(w*(row[-1]+rate[name][2][3]*(m%2==0)-360000*(23-m))for (name,w),row in zip(cw.items(),fields))
   co+=KM*(rho*(2*z-m+pi)+eb*b+sing*(m==1)+dd*m+score(key,fees))
   count+=1;low=co if low is None else min(low,co)
  for f in files:f.close()
  assert e or not eb
  constant=cf-KM*(14*e*eb+sing*n+dd*16*ds)
  val=BASE+cen((99-e)*low+constant,40000*DEN);vals.append(val)
  print('cell',e,n,ds,count,low,'K',val,flush=True)
 # Rate 12, e=2, exactly eight singles on a line; two boundary sites, 24 single-empty neighbors.
 r=next(r for r in H if r[0]==12);assert (r[4],r[6],r[7])==(8760000,44045200,0)
 fixed=BASE+cen(97*(-156901200)+7*r[3]+24*r[4]+2*r[6]-8*r[7],40000);vals.append(fixed)
 print('two empties, eight singles on line:',fixed)
 # e=2, >=9 singles on one line. Raw zero-cost statistics do not depend on b,z or the transfer charges.
 g=[None,None]
 # Use a separate, unconditional rank38 local bound below instead of a zero-empty specialization.
 for m in range(1,24):
  for k in range(4,15):
   if m>(0,0,0,0,1,0,3,6,8,11,15,19,23,23,23)[k]:continue
   if k==9 and m>10 or k==11 and m>18 or k==12 and m>22:continue
   for j in range(max(0,k-7),k//2+1):
    B=comb(14-k,2)-(7-k+j)
    for s in range(max(m,5),min(5*m,comb(k,2)-j-m,84-2*m-B)+1):
     P=max(t*5*m-comb(t+1,2)*s for t in range(6))
     if k==13 and m==23 and s<37:continue
     if k==13 and m==23 and s==37:P=max(P,130)
     if k==13 and m==23 and s==38:P=max(P,121)
     if k==11 and j==5 and m>17 or k==11 and j==4 and ((m==17 and s<29)or(m==18 and s<31)):continue
     if k==12 and (j==6 and m>20 or j==5 and s<m+12 or m==22 and s<36 or m==21 and s<34):continue
     v=19012*k+292*P-13133*m
     g[0]=v if g[0]is None else min(g[0],v)
     if 84-2*m-s>=5:g[1]=v if g[1]is None else min(g[1],v)
 vals.append(BASE+cen(9*(4*19012-13133)+7*g[0]+81*g[1],4));print('at least nine:',g,vals[-1])
 return vals
with TemporaryDirectory()as td:
 vals=ver(Path(td))
 bounds=vals+[1995272,1981261,2012461,1982837,1982154,1989412,1984092]
 K=min(bounds);assert K>=1980603
 def RHS(f,h):return K+292*(comb(f,2)+3*f-h)-18600*f
 def cap(f):return min(comb(f,2),28 if f==25 else 3*f//2)
 whole=min(RHS(f,cap(f))for f in range(26))
 lower=min(RHS(f,cap(f))for f in range(25))
 assert whole>674*2399 and lower>677*2399
 print('PASS: K>=',K,'; full RHS',whole,'>',674*2399,'; F<=24 RHS',lower,'>',677*2399,flush=True)

