"""Exact rank-38 field capacity transfer, original atlas + unres JSON.gz; Python standard library."""
import json,gzip,hashlib,sys
from fractions import Fraction as F
from pathlib import Path
from functools import cache
from math import ceil
p=Path(sys.argv[1]);load=lambda n: gzip.decompress((p/n).read_bytes())
aa=load('atlas.json.gz');bb=load('unres.json.gz')
assert hashlib.sha256(aa).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
assert hashlib.sha256(bb).hexdigest()=='cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7'
a=json.loads(aa);b=json.loads(bb); A=dict(a['ie']); N=a['native']
assert len(A)==len(a['ie']) and all(x['name'].startswith('GLOBAL-') for x in b)
C=lambda m:m*(m-1)//2
def cap(v,w,m):return max(v*j+w*C(j)for j in range(m+1))
from itertools import combinations
for size,need in [(5,2),(6,4),(7,6)]:
 pairs=list(combinations(range(size),2)); tested=0
 masks=[sum(1<<x for x in S)for S in combinations(range(size),5)]
 for T in combinations(pairs,need-1):
  neighbors=[0]*size
  for x,y in T:neighbors[x]|=1<<y;neighbors[y]|=1<<x
  assert any(all((neighbors[x]&mask).bit_count()<=1 for x in range(size) if (mask>>x)&1)for mask in masks)
  tested+=1
 assert tested=={5:10,6:455,7:20349}[size]
print('PASS 20814 extremal low-edge labelled graphs; every five-vertex matching obstruction checked.')
certs=json.loads(r'''{"k3":{"bound":"50492042/1459","prices":[["compat(-2, 22, 1)","4771124169/501896"],["compat(-1, 23, -1)","927419031/62737"],["mark((3, 39), -1)","3054709/3011376"],["mark((3, 39), 0)","3054709/3011376"],["nonneg('W', (-2, 22, 1))","1206867927/501896"],["nonneg('W', (-1, 23, -1))","150981237/62737"],["nonneg('W', (0, 20, -1))","9782487/7295"],["atom471","169516116/1459"],["atom562","58481192/7295"],["atom1000","4723488/226145"],["atom1001","2361744/45229"],["atom1610","19229336280/462503"],["atom1611","50324024520/462503"],["atom2054","23730703920/462503"],["atom3120","3955117320/462503"],["atom3199","638005368/7295"],["atom3481","133056/226145"],["atom3812","53167114/7295"],["atom3820","431870670/462503"],["atom3954","431870670/462503"],["W1","60955/376422"],["121cap","507308/62737"],["HF","277253/62737"],["u26","62275/125474"],["cap:L27","61153/62737"],["RootException:1:8:1:670","22337/30113760"],["RootException:2:0:1:670","9343/30113760"],["no18","-498134/62737"]]}}''')
for name,d in certs.items():
 extra=2; n=140
 @cache
 def row(tag,k):
  v=(N if tag=='N'else A)[k];assert len(v)==138
  return tuple(map(F,v[:-1]))+(F(0),)*extra+(F(v[-1]),)
 def L(*terms):
  out=[F(0)]*n
  for c,v in terms:
   for i,z in enumerate(v):
    if z:out[i]+=F(c)*z
  return tuple(out)
 G=lambda k:row('N','G'+k); U=L((344,row('N','U026')))
 O=row('N','_o');assert O==(0,)*(n-1)+(1,)
 X=tuple(F(i==137 and extra>0)for i in range(n))
 Y=tuple(F(i==138 and extra>0)for i in range(n))
 e20=L((693*344,row('A','atom468')));e22=L((693*344,row('A','atom471')))
 n22=L((F(99*344,11),row('A',"nonneg('W', (0, 22, -1))"))); aD=L((F(1,2),G('016')))
 phys={'HF':L((1,G('222')),(-1,G('014'))),'W1':L((3,G('024')),(-693*344,row('A','atom474')),(-6,G('121')),(8316,O)),
       '121cap':L((2772,O),(-1,G('121'))),'u26':U,'no18':G('018'),'no20':G('020'),
       'non:L28':X,'max:L28':L((1782,O),(-1,X)),'cap:L28':L((1,G('020')),(-1,e20),(-1,X)),'cap:L27':L((1,n22),(F(-1,2),e22),(-1,Y))}
 def frame(key):
  _,uv,t=key.split(':'); k=int(t);u=F(24 if uv.startswith('(Fraction(24,')else 32);v=F(15,2)
  assert uv==f'(Fraction({u}, 1), Fraction(15, 2), 0)' and u>=v
  p0,p1,ph=[max(70*j+u*C(j)-(u-v)*max(0,2*(j-4))for j in range(m+1))for m in [7,5,6]]
  q0,q1,q2=[cap(48,-u/2,m)for m in [6,5,1]]; qedge=min(q0-q1,(q0-q2)/2)
  rr=cap(30,-2*v,5)
  assert q0>=q1 and p0>=ph and q0-qedge>=q1 and q0-2*qedge>=q2
  return L((3,G('028')),(8,G('026')),(rr/2,G('024')),(q0/2,n22),(p0/2,G('020')),
    (-(p0-p1)/2,e20),(-qedge/2,e22),(381-F(106*k,11),aD),(F(53*k*k,11),O),
    (-(p0-ph)/2,X),(-(q0-q1)/2,Y))
 def get(k):
  if k.startswith('['):
   j,s,i=json.loads(k);tag,v,m=b[j][s][i]
   assert s in ('e','i') and tag[0] in ('cone','color')
   if s=='e':assert tag[0]=='color'
   else:assert F(m)>0
   return L(*[(F(w),row('A','atom'+t))for t,w in v.items()]),s
  if k in phys:return phys[k],('m' if k in ('no18','no20')else 'i')
  if k.startswith('RootException:'):
   _,c,kP,l,t=k.split(':');c,kP,l,t=map(int,(c,kP,l,t))
   assert (c,kP,l,t) in [(1,8,1,670),(2,0,1,670)]
   pk=[30,27,28,25,22,19,16,12,8] if c else [30,31,32,28,24,21,18,13,8]
   d=F(max(f-l*(8-j)for j,f in enumerate(pk)),2)
   cost=70+24*l+240*(c==2)
   p0,p1,p6=[max(cost*j+96*C(j)-81*2*max(0,j-4)for j in range(m+1))for m in (7,5,3)]
   return L((3,G('028')),(8,G('026')),(15,G('024')),(24,n22),(-24,Y),(F(p0,2)+120*kP,G('020')),(-F(p0-p1,2)+6*kP,e20),(-F(p0-p6,2),X),(381+48*d-F(106*t,11),aD),(F(53*t*t,11)+99792*l,O)),'i'
  if k.startswith('Frame:'):return frame(k),'i'
  assert k.startswith(('nonneg(','compat(','mark(','atom'));return row('A',k),'i'
 S=L((8,G('016')),(9,G('018')),(1,U),(1,G('337')))
 tar=L((2,S),(-110880,O),(-1,X),(-1,Y))
 terms=[];seen=set();ss=F(0)
 for k,w in d['prices']:
  assert k not in seen;seen.add(k);w=F(w);r,side=get(k)
  if side=='i':assert w>0
  if side=='m' and k=='no18':ss=w
  if k=='no20':assert name=='pure'
  terms.append((w,r))
 bound=F(d['bound'])
 assert L(*terms,(bound,O))==tar
 assert ceil(bound)==34608
 assert ss==-F(498134,62737)
 print(name,'PASS',n,'coordinates;',len(seen),'prices;',bound,'signed moved 018 multiplier',ss)
