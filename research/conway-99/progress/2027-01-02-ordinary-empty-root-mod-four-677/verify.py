"""Exact ordinary-star receipts for T+13N >= 677. Standard library/C++17."""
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
 cases=[('e0-n0',g['rows'][0]),('e0-n2',g['rows'][4]),('e1-n2',g['rows'][5])]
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
  mns={};count=0;cf=0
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
   for t in tags:mns[t]=min(co,mns.get(t,co))
  for f in files:f.close()
  lo=(99-e)*mns['any']
  if label=='e0-n2':lo=83*mns['any']+16*mns['weak']
  if label=='e1-n0':
   vb=min(mns['source'],mns['except']);lo=84*mns['out']+13*vb+mns['except']
  ans[label]=BASE+cen(lo+cf,den);print(label,count,mns,ans[label],flush=True)
 return ans
def q5():
 f,ss=rd('2027-01-01-ordinary-661-forces-2196','verify.py','40aeedb53de0794311f9283e672a8b6d9c74a50ad422a82c11c9add440ab7d9c')
 ss=ss[:ss.index('K0 =')];st='C = 19012*k';assert ss.count(st)==1
 ss=ss.replace(st,'if m>22 or (m>=20 and 173*s<190*k+171*m):continue\n                    if m>=20:P=max(P,up(47124*k+80661*m-50295*s,4865))\n                    if (k,m,s)==(10,15,25):P=max(P,76)\n                    '+st)
 gg={};exec(ss,gg);q=min(C-911*b for m,P,C,b,j in gg['stars'](5));assert q==-15657
 return BASE+cen(94*q,4)
def large():
 gmin=[10**12]*3
 for k in range(4,15):
  for j in range(max(0,k-7),k//2+1):
   B=comb(14-k,2)-(7-k+j)
   for m in range(1,(0,0,0,0,1,0,3,6,8,10,15,18,22,22,22)[k]+1):
    for s in range(max(m,5),min(5*m,comb(k,2)-j-m,84-2*m-B)+1):
     if k==11 and (j==5 and m>17 or j==4 and (m==17 and s<29 or m==18 and s<31)):continue
     if k==12 and (j==6 and m>20 or j==5 and s<m+12 or m==22 and s<36 or m==21 and s<34):continue
     if m>=20 and 173*s<190*k+171*m:continue
     P=max(i*5*m-comb(i+1,2)*s for i in range(6))
     if m>=20:P=max(P,cen(47124*k+80661*m-50295*s,4865))
     C=19012*k+292*P-13133*m;U=84-2*m-s
     for i,t in enumerate((0,4,6)):
      if U>=t:gmin[i]=min(gmin[i],C)
 print('large',gmin)
 return min(BASE+cen(8*(4*19012-13133)+8*gmin[0]+8*gmin[1]+(75-e)*gmin[2],4) for e in (1,2))
with TemporaryDirectory()as temp:
 td=Path(temp);tmp=run([str(g['compile'](td,'tip',g['tip']))],stdout=-1,check=True).stdout;assert len(tmp.splitlines())==2523
 data=b'2523\n'+tmp+b'\n';vals=replay(td,data)
 sw=rd(p657,'price.cpp','0dee2d658130df60c43335e1b80916c812a95c17d850084d2949ad4123136d03')[1]
 z='if(m==1&&(k!=4';assert sw.count(z)==1
 sw=sw.replace(z,'if(m>22 || m==1 || m%2==0)continue;\n        '+z)
 r=next(r for r in g['H']if r[0]==12)
 rec=run([str(g['compile'](td,'odd',sw))],input=data+' '.join(map(str,r)).encode()+b'\n',stdout=-1,check=True)
 br,oq=map(int,rec.stdout.split());assert (br,oq)==(12,-135763000)
 q=-156901200
 for n in (1,2):
  vals['e2-n'+str(n)]=BASE+cen(97*q+24*r[4]+(4 if n==1 else 6)*r[6]+(7*(oq-q) if n==1 else 0),40000)
 r=next(x for x in g['ws'](root/p660/'weights.txt','d336556b3754d8554813eeba2bc1da13c361a2a0271f995bf64024075899c5ec') if x[0]==6)
 q,oq=-161362390,-133433811 # Already cold-verified restricted odd rate in 676.
 for n in (1,2):vals['e3-n'+str(n)]=BASE+cen(96*q+30*r[4]+(4 if n==1 else 6)*r[6]+(7*(oq-q)if n==1 else 0),40000)
vals['e5']=q5();vals['eight-on-line']=large()
vals.update({'e0-n1':1986599,'e0-n3+':1995272,'e1-n1':2000545,'e2-n0':2012461,'e3-n0':2032657,'e3-large':2066320,'e4':1989412,'e6+':1998956})
print('bounds',vals);K=min(vals.values());cor=lambda f:292*(comb(f,2)-min(comb(f,2),28 if f==25 else 3*f//2)+3*f)-18600*f
rhs=K+min(map(cor,range(26)));rhs24=K+min(map(cor,range(25)));assert K>=1985401 and rhs>676*2399
print('PASS',K,rhs,rhs24,'vs',676*2399)

