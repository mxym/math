"""All rank-38 palettes; no appearance or absence equality is ever introduced."""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import hashlib,base64,sys,runpy,json
p=Path(__file__).resolve().parent
from itertools import combinations,product
import tarfile,gzip
if len(sys.argv)==6:
 atlas,basep,stockp,sta,cf=map(Path,sys.argv[1:]);sys.argv=['verify',str(atlas),str(basep),str(stockp)]
elif len(sys.argv)==1:
 sta=p.parent/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz';cf=p.parent/'2026-12-29-no026-complete337flags'/'flags.py'
else:raise SystemExit('need zero or five explicit input files')
if len(sys.argv)==4:
 data=Path(sys.argv[1]).read_bytes();base=Path(sys.argv[2]).read_bytes();stock=Path(sys.argv[3])
else:
 assert len(sys.argv)==1;up=p.parent
 data=base64.b64decode(b''.join((up/'2026-12-23-rank38-four-family-overlap-2986'/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 base=(up/'2026-12-24-rank38-global-small-shelf-prices'/'verify.py').read_bytes()
 stock=up/'2026-12-26-rank38-three-stock-whole-rank'/'check.py'
sb=stock.read_bytes();assert hashlib.sha1(b'blob '+str(len(sb)).encode()+b'\0'+sb).hexdigest() in ('774e9d86cb7394b7669ea791def057302fb8ea4c','f3e566dcd77e807634d5f7d0c15bfb1946737f30')
r,k,ar,D,N,a,b,x,vs,L,o=runpy.run_path(str(stock))['replay'](data,base,None)
assert not any(n in k for n in ('B0','Fabs','Babs','W0','Ecap')) and not any(n.startswith('absent')for n in k)
Fa=ar['G014']/2;g=ar['G121'];B=ar['G337'];A125=344*ar['U125'];A127=344*ar['U127']
r['FM']=ar['G222']-2*Fa;r['highF']=54*o-Fa;r['hiD']=141*o-D;r['a10']=12*D-a[10]
r['M16']=11*a[10]-2*sum(tr.count(16)*v for (tr,j),v in vs.items()if isinstance(tr,tuple))
H=ar['C028']/2;T0=vs[(20,24,28),1];U0=vs[(22,22,28),1];z0=sum(j*vs[(16,28,28),j]for j in range(3))
r['025']=25*H-vs['c',4];r['H0']=21*H+9*z0-T0-U0
r['secD']=140*D-2*sum(b.values());r['rank44']=256*D+2*sum(i*i*y for i,y in b.items())-F(256,44)*(D+2*sum(b.values()))
for j in (3,5,6,8):k['b'+str(j)]=b[j]
r['actual:a']=A125;r['actual:u']=A127;r['Nat5000']=2*sum(a.values())-10000*N+5000*5001*o
v=vs;T=L[26]-4*g
r['active']=2772*o-g-8*D
r['ecap']=4*T-(119196*r['atom478']-6*g)
r['026W']=2860704*r['atom2813'];r['uncapped026']=2*(119196*r['atom478']-6*g)-238392*r['atom3654']+9*g
r['pos127']=693*344*(r['atom774']-r['atom3808'])+2*ar['G226']-2*8316*344*r['atom2633']
r['pos127cap']=3*A127-r['pos127'];r['pos125']=2*A125-693*344*r['atom772']
act={'d':D,'l':L[20],'k':L[24],'g':g,'a':A125,'u':A127,'c':ar['G226'],'v':ar['G228'],'w':ar['G230']}
for j,w in act.items():r['actual:'+j]=w
target=act.copy()
for l,c in [('d',16),('l',20),('k',24)]:
 target[l]+=a[(36-c)//2]+b.get((32-c)//2,0)+x.get((34-c)//2,0)+sum(w for (tr,i),w in v.items()if isinstance(tr,tuple)and c in tr)
target['d']+=sum(b.values())+sum(x.values())
assert hashlib.sha256(sta.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
canonical=runpy.run_path(str(cf))['canonical']
with tarfile.open(sta,'r:gz')as f:raw=json.loads(gzip.decompress(f.extractfile('./shells.json.gz').read()))['raw']
idx={(ty,w,tuple(z)):i for i,row in enumerate(raw)if isinstance(row,list)for ty,w,z in [row]}
for label,(q,n) in dict(d=(0,16),l=(0,20),k=(0,24),g=(1,21),c=(2,26),v=(2,28),w=(2,30),b=(3,37),u=(1,27),a=(1,25),N=(0,18)).items():
 ids=set()
 for t in (2,3):
  for ne in range(2 if t==2 else 4):
   ed=set([(0,1),(1,2),(0,2)][:ne]);ty=ne if t==2 else 'T'+str(ne)
   for si in product((-1,0,1),repeat=t):
    wd=tuple(canonical(q,n,ed,si))
    for wr in 'WC':
     if (ty,wr,wd)in idx:ids.add(idx[ty,wr,wd])
 row=sum((r['atom'+str(i)]for i in ids),0*o)
 if label=='b':target['b']=B+row
 elif label in ('a','u'):target[label+'all']=row
 elif label=='N':k['Nfull']=row
 else:target[label]+=row
B=ar['G337'];k['Nabs']=N
for n,z in a.items():k['no018.a'+str(n)]=z
for n,z in x.items():k['no018.x'+str(n)]=z
for (tr,i),z in v.items():
 if isinstance(tr,tuple):k['no018.box'+str((tr,i))]=z
r['Tpos']=T-o;r['Tge31']=T-31*o
for aa0,bb0,cc0 in [(1,1,69038),(1,2,90704),(1,3,91139),(2,1,90086)]:r['old-price/'+str((aa0,bb0))]=aa0*B+bb0*T-cc0*o
r['Tirange']=140*D-2*sum(b.values())
for z in (0,1,2,3,4,8,16,24,32,48,64,80,96,120,140):r['Dt/'+str(z)]=2*sum(b.values())-2*z*D+z*(z+1)*o
# Cited Fano/physical prices of the unconditional-(no018) published cone; not exploratory rows.
A125=act['a'];C444=ar['G444'];Z=ar['G335'];G127=ar['G127'];U=344*ar['U228'];V=344*ar['U230'];E26=119196*r['atom478']-6*g
r['minor']=G127-2*Fa+56*o
for tag,bd in [('CZ',C444/2+Z/4),('L',L[20]),('V',V/2)]:r['pairs'+tag+'103']=G127/2+3*bd-103*Fa+4473*o
r['viaL']=A125+G127/2+L[20]-54*Fa+1485*o
r['allUZ']=L[24]+U/2+Z/4-54*Fa+1485*o;r['allCZ']=L[24]+C444/2+Z/4-54*Fa+1485*o;r['edgeCZ']=E26/3+G127/2+C444/2+Z/4-54*Fa+1485*o;r['Zext']=Z-16*Fa+864*o

ls='abcdgkluvw'
frontier={''.join(v)for v in combinations(ls,3)if 'b'in v and set(v)&set('ak')and set(v)&set('gluw')}
assert frontier=={'abg','abl','abu','abw','bgk','bkl','bku','bkw'}
ans={};terms=0
for f in sorted(p.glob('pay-*.json')):
 z=json.loads(f.read_text());allow=z['allow']; missing=set(ls)-set(allow)
 assert allow in frontier and allow not in ans
 Q=sum((target[l]for l in missing),0*o)
 if 'c'in missing and 'u'in missing:Q+=target['uall']+G127
 if 'a'in missing and 'd'in missing:Q+=target['aall']
 fl=F(z['floor']);assert fl>0;val=fl*o;seen=set()
 for ty,n,s in z['rows']:
  w=F(s);assert w and (ty,n)not in seen;seen.add((ty,n))
  if ty=='i':
   assert w>0 and n!='feasibleunder'
   val+=w*r[n]
  else:assert ty=='e';val+=w*k[n]
 assert len(o)==221 and val==Q
 ans[allow]=ceil(fl);terms+=len(seen)
 print('excluded',allow,'positive floor (rounded)',ceil(fl),'multipliers',len(seen))
assert frontier-set(ans)=={'abl','abw'}
for allow,goal,exp in [('abl','F',27),('all','R',1089)]:
 z=json.loads((p/('window-'+allow+'_'+goal+'.json')).read_text());assert(z['allow'],z['goal'])==(allow,goal)
 K=k.copy();R=r.copy()
 if allow!='all':
  missing=set(ls)-set(allow)
  for l in missing:K['zero/'+l]=target[l]
  if 'c'in missing and 'u'in missing:K['zero127']=target['uall']+G127
  if 'a'in missing and 'd'in missing:K['zero125']=target['aall']
 for l in ls:R['true/'+l]=B if l=='b'else act[l]
 fl=F(z['floor']);seen=set();acc=fl*o
 for ty,n,u in z['rows']:
  w=F(u);assert w and (ty,n)not in seen;seen.add((ty,n))
  if ty=='i':assert w>0;acc+=w*R[n]
  else:assert ty=='e';acc+=w*K[n]
 assert len(acc)==221 and acc==({'F':Fa,'R':L[20]+ar['G230']}[goal]) and ceil(fl)==exp
 terms+=len(seen);print('exact',allow,goal,ceil(fl),len(seen))
 if allow=='abl':assert 'k'not in allow and 'w'not in allow and 1<ceil(fl)
assert terms==1121
print('PASS: only 026,337,125,230 not excluded at four markers; full-entrance L20+G230 >=1089; eight exact prices;',terms,'terms.')
