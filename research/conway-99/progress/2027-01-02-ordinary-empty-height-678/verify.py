"""Rank-38 ordinary inventory, one-empty height and subset-boundary ledger."""
from pathlib import Path
from hashlib import sha256
from math import comb
from tempfile import TemporaryDirectory
from subprocess import run
import sys
if not __debug__:raise RuntimeError('run with assertions')
here=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve() if len(sys.argv)==2 else here.parent
assert len(sys.argv)<=2
def rd(dirname,name,digest):
 f=root/dirname/name;b=f.read_bytes();assert sha256(b).hexdigest()==digest,f;return f,b.decode()
p676='2027-01-02-ordinary-low-stars-676';p675='2027-01-02-ordinary-directed-675';p660='2027-01-01-ordinary-missed-arrow-660';p657='2027-01-01-ordinary-two-way-657'
rd(p657,'price.cpp','0dee2d658130df60c43335e1b80916c812a95c17d850084d2949ad4123136d03')
rd(p660,'price.cpp','3c4688c99ce594081264bae5068f61138f235acf7846d31c5a63744d29693c16')
rd(p660,'weights.txt','d336556b3754d8554813eeba2bc1da13c361a2a0271f995bf64024075899c5ec')
rd(p657,'weights.txt','23fc253a093fbcb39d328e0d10735a44714e71837cc368f62fb383c05ac92eb5')
f,s676=rd(p676,'verify.py','132cb98a22f57fbce5bb75a0b661f326951da90e4ecfdd08de270d842be22f47')
rd(p676,'local.py','a673e488800d57897de20adca0998b217a10f95092b88b1b8a748031461720de')
sys.argv=[str(f)];g={'__file__':str(f)}
exec(s676[:s676.index('\nwith TemporaryDirectory()as td:')],g)
g5=g['data0'];BASE=g['BASE'];cen=g['cen'];DEN=g['DEN'];KM=g['KM'];den=40000*DEN
def cxx(s):
 assert s.count('m<=M[k]')==1;s=s.replace('m<=M[k]','m<=min(M[k],22)')
 a='if(s*((k-2)/2)<5*m)continue;';assert s.count(a)==1
 return s.replace(a,'if(m>=20 && 173*s<190*k+171*m)continue; if(m>=20)p=max(p,(47124*k+80661*m-50295*s+4864)/4865);\n'+a)
def lowcap(q):
 m,k,j,s,z,o,b,pi=q;d=14-k-b;w=min(7-k+j,d//2);gap=comb(k,2)-j-m-s
 bot=max(0,2*z-gap);l=max(0,min(12,z,gap+2*(d-1)+10*(w>0)))
 return d if l<=1 else min(d,(d*l-bot)//(l-1))
def replay(td,data):
 exe=g['compile'](td,'star',cxx(g['physical'](g['record'](g['S']))))
 cases=[('e0-n1',g['rows'][3]),('e0-n0',g['rows'][0]),('e0-n2',g['rows'][4]),('e1-n2',g['rows'][5])]
 e,n,ds,cw,(rho,eb,sing,dd),fees=g5['rows'][4]
 cases.append(('e1-n0',(e,n,ds,cw,rho,eb,sing,dd,fees,[],0,0)))
 ans={}
 for nm in sorted(set(nm for _,row in cases for nm in row[3])):
  e,alpha,r=g['rate'][nm]
  with (td/nm).open('wb')as out:run([str(exe)],input=data+' '.join(map(str,[alpha]+r)).encode()+b'\n',stdout=out,check=True)
 for label,(e,n,ds,cw,rho,eb,sing,dd,fees,graph,nb,cap) in cases:
  if label=='e0-n0':ds=136
  if label=='e1-n2':nb=6
  assert sum(cw.values())==DEN and min(cw.values())>=0
  mns={};per={};cube={};incoming={};count=0;cf=0
  for nm,wt in cw.items():
   ee,al,r=g['rate'][nm];assert ee==e;cf+=wt*(14*e*(r[4]+al)+nb*r[6]-cap*r[7])
  cf-=KM*(eb*14*e+sing*n+dd*16*ds+sum(11*n0*fee for e0,n0,fee in graph))
  files=[(td/nm).open('rb')for nm in cw]
  for lines in zip(*files,strict=True):
   a=[list(map(int,v.split()))for v in lines];q=a[0][:-1];assert all(v[:-1]==q for v in a);m,k,j,s,z,O,b,pi=q
   if not n and m==1:continue
   sc=g5['score'](q,fees)if label=='e1-n0'else g['score'](q,fees,graph)
   co=sum(wt*(v[-1]+g['rate'][nm][2][3]*(m%2==0)-360000*(23-m))for (nm,wt),v in zip(cw.items(),a))
   co+=KM*(rho*(2*z-m+pi)+eb*b+sing*(m==1)+dd*m+sc)
   tags=['any'];count+=1
   if label=='e0-n2' and m>=2 and lowcap(q)>=1:tags.append('weak')
   if label=='e1-n0':tags.append('out' if not b else 'source' if q[:4]==[22,12,5,39] and z==0 else 'except')
   key=(m,2*z-m+pi,b,int(b==1 and not(q[:4]==[22,12,5,39]and z==0)),int(lowcap(q)>=1))
   cube[key]=min(co,cube.get(key,co))
   if label=='e1-n0' and b:
    u=14-k;w0=7-k+j;d=u-1
    ca=min(12,k-1,m);cb=min(12,k,m,24-m);mx=max(ca,cb)if w0 else ca
    other=max(ca*min(u-2*w0,d)+cb*max(0,d-(u-2*w0)),cb*min(2*w0,d)+ca*max(0,d-2*w0))
    a0=max(0,O-other);a1=mx
    key=(m,z,a0,a1,key[3])
    incoming[key]=min(co,incoming.get(key,co))

   for t in tags:
    mns[t]=min(co,mns.get(t,co));pk=(t,m);per[pk]=min(co,per.get(pk,co))
  for f in files:f.close()
  ans[label]=(cf,dd,per,cube,incoming)
  print('nodes',label,count,len(cube),len(incoming),flush=True)
 return ans

def moments(td,data):
 out={}
 for e,br,dirname in ((2,12,p657),(3,6,p660)):
  sw=(root/dirname/'price.cpp').read_text().replace('ll weighted=INF;','ll weighted=INF;map<tuple<int,int,int>,ll> ar;')
  sw=sw.replace('weighted=min(weighted,cost);','auto zkey=make_tuple(m,2*z-m+pi,b);ll cc=cost+single*(b==1);if(!ar.count(zkey)||cc<ar[zkey])ar[zkey]=cc;weighted=min(weighted,cost);').replace('cout<<branch<<" "<<weighted<<endl;', 'for(auto a:ar)cout<<get<0>(a.first)<<" "<<get<1>(a.first)<<" "<<get<2>(a.first)<<" "<<a.second<<"\\n";')
  x='if(s*((k-2)/2)<5*m)continue;';assert sw.count(x)==1
  sw=sw.replace(x,'if(m>22||m>=20&&173*s<190*k+171*m'+')continue;if(m>=20)p=max(p,(47124*k+80661*m-50295*s+4864)/4865);'+x)
  row=next([int(v)for v in xx.split()]for xx in (root/dirname/'weights.txt').read_text().splitlines()if xx.split()and int(xx.split()[0])==br)
  r=run([str(g['compile'](td,'cost'+str(e),sw))],input=data+' '.join(map(str,row)).encode()+b'\n',stdout=-1,check=True);out[e]=[tuple(map(int,l.split()))for l in r.stdout.splitlines()]
  print(e,len(r.stdout.splitlines()),flush=True)

 return out
from itertools import combinations,combinations_with_replacement
def eg(e):
 ab=set()
 for mask in range(1<<comb(e,2)):
  g=[0]*e
  for k,(i,j)in enumerate(combinations(range(e),2)):
   if mask>>k&1:g[i]|=1<<j;g[j]|=1<<i
  if any((g[i]&g[j]).bit_count()>2-((g[i]>>j)&1)for i,j in combinations(range(e),2)):continue
  q=sum(v.bit_count() for v in g)//2
  ab.add((14*e-2*q,2*comb(e,2)-q-sum(comb(v.bit_count(),2)for v in g)))
 return sorted(ab)
def e5price():
 d='2027-01-01-ordinary-661-forces-2196';src=rd(d,'verify.py','40aeedb53de0794311f9283e672a8b6d9c74a50ad422a82c11c9add440ab7d9c')[1].split('K0 =')[0]
 a='yield m, P, C, 2*z-m+pi, 2*pi-b*cap';assert src.count(a)==1;src=src.replace(a,a+', b')
 a='C = 19012*k';assert src.count(a)==1;src=src.replace(a,'if m>22 or (m>=20 and 173*s<190*k+171*m):continue\n                    if m>=20:P=max(P,up(47124*k+80661*m-50295*s,4865))\n                    if (k,m,s)==(10,15,25):P=max(P,76)\n                    '+a)
 env={};exec(src,env);v=list(env['stars'](5));assert len(v)==20996
 # integer forms at denominator 36
 rows=[(-385462,32306,16153,-265109,164090),(-546992,32306,0,-22814,131784)]
 for q,t,r,B,bb in rows:
  assert t>=2*r>=0 and all(36*C>=q+t*Y-r*J+B*b+bb*comb(b,2) for m,P,C,Y,J,b in v)
 return min(max(BASE+cen(94*q+B*b+bb*dd,144)for q,t,r,B,bb in rows)for b,dd in eg(5))
def core():
 I=[43,86,89,101,149,172,178,202];g=[sum(1<<(8+j)for j in range(8)if a>>j&1) for a in I]+[sum(1<<i for i in range(8) if I[i]>>j&1)for j in range(8)]
 T=[set() for _ in range(8)]
 for n in range(1,8):
  for U in combinations(range(16),n):
   X=sum(1<<i for i in U);r=0;w=0
   for i in U:r|=g[i];w+=(g[i]&~X).bit_count()
   T[n].add(((r&~X).bit_count(),w))
 b=[min(x for x,y in t)for t in T[1:]];edges=[min(y for x,y in t) for t in T[1:]]
 assert b==[4,6,7,7,7,7,7] and edges==[4,6,8,8,10,10,10]
 assert all(7*h>8*n for n,h in enumerate(edges,1))
def boundary(n):return 4 if n==1 else 6 if n<=3 else 7 if n<=7 else 8 if n<=14 else 9
def multie(e,ar):
 # Coefficients for Y, b, binom(b,2), n_single lower, parity lower, sum-m upper, n_single upper (units of 1/1000).
 bank={2:[[2172057143,28609485714,-22640000000,0,19267114286,0,-201418942857],[1529971429,16409857143,-14460057143,0,13488342857,0,-148125828571],[0,8760000000,-17520000000,0,0,0,0],[-2445400000,-3467000000,-17520000000,220086000000,0,0,0],[-2938100000,-6915900000,-15549200000,264429000000,0,0,0]],3:[[2013810000,23820000000,-7860476000,0,34629049000,0,-190189045000],[2010806385,23792967462,-7866483231,0,34680110462,0,-190008828077],[1699048111,20987143000,-8489999778,0,35927143556,0,-167250474111],[500,6192381500,-12384762000,0,27928572500,0,-27928570000],[500,6192381500,-12384762000,0,0,0,0],[-2819285000,-5084761000,-15304761000,253735697000,0,0,0]]}
 fee=44045200 if e==2 else 106799524;rows=[]
 for y,B,L,n,o,d,N in bank[e]:
  assert min(n,o)>=0 and max(d,N)<=0
  a=min(1000*c-y*h-B*b-L*comb(b,2)-(n+N)*(m==1)-o*(m%2)-d*m for m,h,b,c in ar)
  rows.append((a,B,L,n,o,d,N))
 def price(n,bs):
  return min(max(BASE+cen((99-e)*a+B*be+L*L0+(n0+n1)*n+8*o+2176*d+bs*fee*1000,40000000)for a,B,L,n0,o,d,n1 in rows)for be,L0 in eg(e))
 vals=[]
 for n in range(1,100-e):
  B=boundary(n);v=price(n,B)
  if e==2 and 8<=n<=14 and v<1987800:
   # If B=8 and all nonsingles are 22 then total divisibility forces n=14; the edge boundary excludes it.
   assert (22*(97-n)+n)%16 or n==14
   q=min(c-8760000*(b==1)for m,h,b,c in ar);t=min(c-8760000*(b==1)for m,h,b,c in ar if 2<=m<=21)
   assert q==-156901200 and t==-135763000
   v=min(price(n,9),BASE+cen(96*q+t+24*8760000+8*fee,40000))
  vals.append(v)
 return min(vals)
def mdp(c,count,e,n,dd):
 # discarded odd multiplicities are either none at all or at least eight with the n singles
 from array import array
 inf=10**23;D={(0,0):0}
 # Only retain paths that can stay within the uniform target using per-m lower bounds? Not needed.
 for i in range(count):
  H={}
  for (t,o),v in D.items():
   for m,w in c.items():
    if m<2 or t+m+n>2176:continue
    k=(t+m,min(8,o+(m%2)));v0=v+w
    if v0<H.get(k,inf):H[k]=v0
  D=H
 return min(v+dd*(2176-n-t) for (t,o),v in D.items()if (n+t)%16==0 and (n+o==0 or n+o>=8))+n*c.get(1,0)
def singlecases(cases):
 out={};cp=lambda per:{m:v for (t,m),v in per.items()if t=='any'}
 for n in [1,2]:
  label='e0-n'+str(n);cf,dd,per,V,A=cases[label]
  # Compact pointwise certificate; constants are minimized exactly over the domain.
  # weights for Y, odd, single (the count here is exact), lowcap>=1.
  ty,po,sn,ww=(-17536000,4934639284000,-26893655694000,21959078620000)
  C=min(val-ty*y-po*(m%2)-sn*(m==1)-ww*w for (m,y,b,ex,w),val in V.items())
  out[label]=BASE+cen(cf+99*C+8*po+n*sn+(10 if n==1 else 16)*ww,den)
 cf,dd,per,V,A=cases['e0-n0'];c=cp(per)
 out['e0-n0']=BASE+cen(cf+mdp(c,99,0,0,dd*KM),den)
 cf,dd,per,V,A=cases['e1-n2'];c=cp(per);assert dd==0 and g['rate']['e4'][2][6]==g['rate']['d4'][2][6]==60191667
 for n in (2,3):out['e1-n'+str(n)]=BASE+cen(cf+mdp(c,98-n,1,n,0),den)
 out['e1-n4+']=BASE+cen(cf+98*min(c.values())+DEN*60191667,den)
 return out
def no_single(R):
 cf,dd,per,V,A=R;assert dd==0
 # cap D<=128 using the unconditional coarse lower bound 11 per source on the incoming load.
 cy,cb,cm,cI=-553234005824,-52570548759834,-1426951083704,301867224249
 a=min(c-cy*y-cb*b-cm*m-cI*(8*b*m+4*b*(m+y)-44*(b-ex)-m)for (m,y,b,ex,w),c in V.items())
 small=BASE+cen(cf+98*a+14*cb+16*128*cm,den);assert small==1988270
 z0=min(c for (m,y,b,ex,w),c in V.items()if not b);z1=min(c for (m,y,b,ex,w),c in V.items()if b and not ex)
 bound=(1987800-BASE)*den-cf-84*z0-14*z1
 opts={}
 for (m,z,a0,a1,exc),c in A.items():
  if not exc:assert a0==a1==11
  if exc and c-z1<bound:
   key=(m,z,a0);opts[key]=min(opts.get(key,10**20),c-z1)
 L=sorted((c,*k)for k,c in opts.items()if not any(k[:2]==kk[:2] and kk[2]<k[2] and cc<=c for kk,cc in opts.items()))
 m0=L[0][0];assert m0>0 and 6*m0>=bound
 ncase=[0]*6
 for j in range(1,6): # j=0 is ruled out by 4 | sum a.
  rows=[x for x in L if x[0]+(j-1)*m0<bound]
  for r in combinations_with_replacement(rows,j):
   if sum(x[0]for x in r)>=bound:continue
   S=22*(14-j)+sum(x[1]for x in r)
   if S%2:continue
   Bmin=max(0,129-S//2+cen(11*(14-j)+sum(x[3]for x in r),4))
   assert all(sum(min(x[2],b)for x in r)<2*b for b in range(Bmin,137))
   ncase[j]+=1
 print('one empty high-D',bound,len(L),ncase,flush=True)
 return min(small,1987800)
with TemporaryDirectory()as te:
 td=Path(te);tmp=run([str(g['compile'](td,'tip',g['tip']))],stdout=-1,check=True).stdout;assert len(tmp.splitlines())==2523
 data=b'2523\n'+tmp+b'\n';cases=replay(td,data);ar=moments(td,data)
core();out=singlecases(cases);out.update({'e1-n0':no_single(cases['e1-n0']),'e2-positive':multie(2,ar[2]),'e3-positive':multie(3,ar[3]),'e5':e5price()})
# Previously cold-verified on these scopes, without further cuts.
out.update({'e0-n3+':1995272,'e1-n1':2000545,'e2-n0':2012461,'e3-n0':2032657,'e3-large':2066320,'e4':1989412,'e6+':1998956})
# Reuse the already certified unrestricted 677 eight-on-one-line calculation; hash the upstream source.
sp=rd('2027-01-02-ordinary-empty-root-mod-four-677','verify.py','6c9874382e77636c334e7687611057c6c4e553444e9e4bd348944bb29cfa9748')[1]
ctx={'BASE':BASE,'cen':cen,'comb':comb};exec(sp[sp.index('def large():'):sp.index('with TemporaryDirectory()as temp:')],ctx);out['eight-on-one']=ctx['large']()
K=min(out.values());cor=lambda f:292*(comb(f,2)-min(comb(f,2),28 if f==25 else 3*f//2)+3*f)-18600*f
rhs=K+min(map(cor,range(26)));rhs24=K+min(map(cor,range(25)))
print(out,flush=True);print('PASS',K,rhs,rhs24,flush=True)
assert K>=1987800 and rhs>677*2399 and rhs24>680*2399
