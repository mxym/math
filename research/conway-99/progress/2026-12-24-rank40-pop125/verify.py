from fractions import Fraction as F
from itertools import product
import json,gzip,ast,hashlib,sys,tarfile
def make(A,zc,palette):
 keys=['a0','a1','a2','a3','a4','E6','E7','E8','c3','c4','T0','T1','U0','U1']
 dim=153
 def lift(v):return [*map(F,v[:-1]),*([F(0)]*14),F(v[-1])]
 def mix(pairs):return [sum((c*v[i]for c,v in pairs),F(0))for i in range(dim)]
 zero=[F(0)]*dim;o=zero.copy();o[-1]=1
 N={k:lift(v)for k,v in A['native'].items()if len(k)==4 and k[0]in 'GC'}
 N.update({'u'+k[1:]:[50*x for x in lift(v)]for k,v in A['native'].items()if len(k)==4 and k[0]=='U'})
 N['o']=o
 for i,k in enumerate(keys):v=zero.copy();v[138+i]=1;N[k]=v
 def lc(z):return mix([(F(a),N[k])for k,a in z.items()])
 N['L018']=lc({'G018':F(1,2)});N['L020']=lc({'G020':F(1,2)});N['L024']=lc({'G024':F(1,2)})
 N['L022']=lc({'G018':4,'o':F(-8225,2),'G014':F(-7,4),'C014':F(-343,4),'G020':F(-7,4),'G024':F(-1,4),'G335':F(-1,2),'G333':-1})
 base=dict(A['ie']); color={}
 for u in zc:
  for t in 'ie':
   for tag,vec,w in u[t]:
    if tag[0]in ('color','cone'):
     assert t=='e'or F(w)>0
     assert color.setdefault(str(tag),(t,vec))==(t,vec)
 x=(2,0,0,0);D=lambda u,v:sum(a*b*c for a,b,c in zip(u,v,(1,1,1,3)))%7;V=list(product(range(7),repeat=4))
 pos={'same+':x,'same-':tuple(-v%7 for v in x)}
 for y in V:
  if any(y[1:])and D(y,y)==4:pos.setdefault(D(x,y),y)
 assert len(pos)==9
 def probe(h,d,b):
  def fn(a):return (0 if not a and d%2 else (-1 if d%2 and a>3 else 1)*b[min(a,7-a)-(d%2)])
  def hg(a):return [F(1),F(a,18),(44*F(a,18)**2-1)/43][d]
  vs=[(w,fn(D(w,x)))for w in V if D(w,w)==h]
  p={k:sum(a*fn(D(w,y))for w,a in vs)for k,y in pos.items()}
  z={'L018':p['same+']}
  for a,j in zip((0,1,2,3,4,6,7,8),keys[:8]):z[j]=2*hg(a)*p[a%7]
  for a,k in [(3,'same-'),(4,'same+')]:z['c'+str(a)]=2*hg(a)*(p[k]-p[a])
  return lc(z)
 def row(k,side):
  if k in base:
   assert side=='i';return lift(base[k])
  if k.startswith('af')or k.startswith('['):
   t,v=color[k[2:]if k.startswith('af')else str(json.loads(k)[1])];assert t==side
   return mix([(F(j),lift(base['atom'+i]))for i,j in v.items()])
  if side=='e':
   if k=='0-raw026positiveedge-atom3703':
    assert '337'not in palette;return lift(base['atom3703'])
   allow={'G'+a for a in ('016','026','337') if a not in palette and (a!='026' or '121' not in palette)} | {'u'+a for a in '016 018 020 024 026 121 125 127 226 228 230 337'.split() if a not in palette}
   if '020'not in palette:allow.update(('E8','T0','T1'))
   if '024'not in palette:allow.update(('E6','T0','T1'))
   assert k in allow
   return N[k]
  if k in keys:return N[k]
  if k.startswith('probe'):return probe(*ast.literal_eval(k[5:]))
  if k.startswith('sum/'):
   a=int(k[4:]);return lc(dict({j:2 for j in keys[:8]},L018=1-2*a,o=a*a))
  if k.startswith('c4chord'):
   t=int(k[7:]);return lc({'C028':F(t*(t+1),4),'T0':1,'U0':1,'c4':-t})
  if k.startswith('c4nnchord')or k=='c4nnpair':
   t=1 if k=='c4nnpair'else int(k[9:]);z=F(t*(t+1),4);return lc({'G028':z,'C028':-z,'T1':1,'U1':1,'a4':-t,'c4':t})
  if k.startswith('stock'):
   sh=k[5:7];i=int(k.split('/')[1]);p=[(1,0,0),(0,1,0),(0,0,1),(0,1,1),(1,1,0),(1,0,1),(-1,1,1),(1,-1,0),(1,0,-1)]
   ds=[8,12,12,15,20,18,9,4,8]if sh=='24'else [12,21,40,51,29,51,40,7,9]
   e,na,nn,j=('E6','T0','T1',1)if sh=='24'else('E7','U0','U1',2)
   a,b,c=p[i];return lc({'L0'+sh:ds[i],e:-a,na:-j*b,nn:-j*c})
  if k.startswith('recE8'):
   t=int(k[5:]);return lc({'L020':t*t,'E8':53-2*t,'T0':-6})
  if k=='24no20':assert '020' not in palette;return lc({'L024':2,'E6':-1})
  if k=='22no20':assert '020' not in palette;return lc({'L022':10,'E7':-1})
  if k=='Fno026':return lc({'o':22,'G014':-1})
  if k=='Fonly1':return lc({'o':10,'G014':-1})
  if k=='Fonly0':return lc({'o':2,'G014':-1})
  if k=='HofF':return lc({'G222':1,'G014':-1})
  raise ValueError(k)
 return row
def original(pp, A, zc):
 row=make(A,zc,set(pp['palette']));s=[F(0)]*153
 for side in 'ie':
  assert len(dict(pp[side]))==len(pp[side])
  for k,a in pp[side]:
   a=F(a);assert side=='e' or a>0
   z=row(k,side);s=[b+a*c for b,c in zip(s,z)]
 assert s==[0]*152+[-1]

if __name__=='__main__':
 from pathlib import Path
 # Arguments are the original R40 gzip, the unrestricted replay.tar.gz or its inner gzip, and optionally the price path.
 p=Path(sys.argv[1]);assert hashlib.sha256(p.read_bytes()).hexdigest()=='2d9612bfbc5f2d9cc944f8d479917bd6e42263d3af8c218fa03588df496c7ea4';A=json.loads(gzip.decompress(p.read_bytes()))
 assert len(A['basis'])==139  # graph rank is fixed by the SHA-pinned rank-40 atlas; its internal `rank` is a different statistic
 p=Path(sys.argv[2])
 if tarfile.is_tarfile(p):
  with tarfile.open(p) as t:
   m=[i for i in t.getmembers()if i.name.endswith('certificates.json.gz')];assert len(m)==1;raw=gzip.decompress(t.extractfile(m[0]).read())
 else:raw=gzip.decompress(p.read_bytes())
 assert hashlib.sha256(raw).hexdigest()=='cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7';zc=json.loads(raw)
 pp=json.loads((Path(sys.argv[3])if len(sys.argv)>3 else Path(__file__).with_name('prices.json')).read_text())
 assert pp['palette']==['018','024','127','226','228','230']
 original(pp,A,zc)
 p={k:F(a) for k,a in pp['i']};e={k:F(a)for k,a in pp['e']}
 # Audit the graph restrictions that are freed below, rather than treating 337/020/125 as zero.
 extras_e={k for k in e if not k.startswith(('af','['))}
 assert extras_e=={'T0','T1','E8','u026','u020','u125','G337','G016','u121'}
 assert '0-raw026positiveedge-atom3703'not in e and not set(p)&{'Fonly0','Fonly1','Fno026'}
 extras_i={k for k in p if not(k in dict(A['ie'])or k.startswith(('af','[','sum/','probe','c4chord','c4nnchord')))}
 assert extras_i=={'c3','c4nnpair','stock22/4','stock22/6','24no20','22no20'}
 assert list(map(F,A['native']['G337']))==[50*F(x) for x in A['native']['U337']]
 assert list(map(F,A['native']['G020']))==[50*F(x) for x in A['native']['U020']]
 theta=29*p['stock22/4']+40*p['stock22/6']+10*p['22no20']
 alpha=-e['u125'];beta=theta/2-e['G337'];CE=-e['E8'];c=p['24no20'];j=p['22no20']/4
 assert alpha>beta>0 and CE>0 and c>0 and j>0
 assert -e['T0']>=-e['T1']>=0
 assert F(1)/alpha==F(3174535080,6313067)and 502<1/alpha<503 and 523<1/beta<524
 k20=2*CE+3*j-e['u020']
 k24=(6*c+15*(-e['T0']+CE+F(9,2)*j))/2
 assert k20< -3*alpha and 0<k24<3*alpha
 print('PASS 33+78 exact rows; alpha, beta, C20, C24 =',*[str(x)for x in (alpha,beta,k20,k24)])
 print('PASS at zero 020: N125+B>=503; B-only >=524. Throughout raw016=raw026=0: N125+B+3G024-3G020>=503')
