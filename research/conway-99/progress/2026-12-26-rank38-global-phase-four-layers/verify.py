from itertools import product,permutations,combinations
from collections import Counter
from math import factorial,prod
from fractions import Fraction as F
from pathlib import Path
import gzip,json,tarfile
def native_any(meta):
    shapes=[[(0,0,0),(0,0,0),(0,0,0)],[(0,1,0),(1,0,0),(0,0,0)],[(0,1,0),(1,0,1),(0,1,0)],[(0,1,1),(1,0,1),(1,1,0)]]
    raw=meta['raw']; ids={(e[0],e[1],tuple(e[2])):i for i,e in enumerate(raw) if isinstance(e,list)}
    profiles=[]
    labels=[]
    for e in (0,1):
      for j in range(e+2):
       for k in (e,):
        sig=[(6-2*e,1,{-1:6,0:8}),(2*e,1,{1:1,-1:7,0:6}),(15-2*e,-1,{1:2,0:12}),(2+2*e,-1,{1:3,-1:1,0:10}),(37-e,0,{-1:2,0:12}),(30+6*e,0,{1:1,-1:3,0:10}),(9-5*e,0,{1:2,-1:4,0:8})]
        tri={(-1,1,1):k,(0,1,1):e-k,(-1,-1,1):j,(-1,-1,0):e+1-j,(-1,0,1):36+2*e-2*j-2*k,(0,0,1):6-4*e+2*k+j,(-1,0,0):81-4*e+k+2*j}
        tri[(0,0,0)]=231-sum(tri.values())
        profiles.append((sig,tri));labels.append((e,j,k))
    profiles.append(([(1,3,{-1:14}),(14,-1,{3:1,-1:1,0:12}),(84,0,{-1:2,0:12})],{(-1,-1,3):7,(-1,0,0):84,(0,0,0):140}))
    def ordered(mask,cols,profile):
        sig,tri=profile; colors=Counter()
        for n,t,v in sig:colors[t]+=n
        allE=((0,1),(0,2),(1,2))
        def required(bits):
            req=[e for i,e in enumerate(allE) if (bits>>i)&1];w=len(req)
            if w==3:
                return tri.get(tuple(sorted(cols)),0)*prod(factorial(n) for n in Counter(cols).values())
            if w==2:
                p=next(iter(set(req[0]) & set(req[1])));a,b=(cols[i] for i in range(3) if i!=p)
                return sum(n*v.get(a,0)*(v.get(b,0)-(a==b)) for n,t,v in sig if t==cols[p])
            if w==1:
                a,b=req[0];c=3-a-b
                return sum(n*v.get(cols[b],0) for n,t,v in sig if t==cols[a])*(colors[cols[c]]-(cols[c]==cols[a])-(cols[c]==cols[b]))
            return prod(colors[x]-cols[:i].count(x) for i,x in enumerate(cols))
        return sum((-1)**((bits^mask).bit_count())*required(bits) for bits in range(8) if (bits&mask)==mask)
    def solve(mat,rhs):
        m=[list(map(F,r))+[F(v)] for r,v in zip(mat,rhs)];n=len(m)
        for i in range(n):
            t=next(j for j in range(i,n) if m[j][i]);m[t],m[i]=m[i],m[t]
            m[i]=[val/m[i][i] for val in m[i]]
            for j in range(n):
                if i!=j:
                    c=m[j][i];m[j]=[a-c*b for a,b in zip(m[j],m[i])]
        return [x[-1] for x in m]
    def label(adj,k):
        aut=[p for p in permutations(range(3)) if all(adj[i][j]==adj[p[i]][p[j]] for i in range(3) for j in range(3))]
        mat=[[1,1,1,-9]]+[[3 if i==j else -adj[i][j] for j in range(3)]+[1] for i in range(3)]
        cand=[]
        for p in aut:
            for sign in [-1,1]:
                a=sign;k1=[sign*k[i] for i in p];*ns,h=[-(c.numerator//c.denominator) for c in solve(mat,[a,*k1])]
                A=a+sum(ns); dt=23*sum(x*x for x in ns)+2*sum(x*(7*j+2*a) for x,j in zip(ns,k1))+2*sum(ns[i]*ns[j]*(2-7*adj[i][j]) for i,j in combinations(range(3),2))
                out=[A-9*h,23+dt-22*A*h+99*h*h]+[k1[i]+3*ns[i]-sum(adj[i][j]*ns[j] for j in range(3))+h for i in range(3)]
                cand.append(tuple(out))
        return min(cand)
    tab={};cold={}
    for shp,adj in enumerate(shapes):
        mask=sum(adj[i][j]<<a for a,(i,j) in enumerate(((0,1),(0,2),(1,2))))
        mass=[6*98406,2*49896,2*8316,6*231][shp]
        sums=[0]*len(profiles)
        for c in product((-1,0,1,3),repeat=3):
            num=[ordered(mask,c,prof) for prof in profiles]
            assert min(num)>=0, (shp,c,num)
            sums=[a+b for a,b in zip(sums,num)]
            lab=('T'+str(shp),'C',label(adj,c))
            idx=ids.get(lab)
            if idx is None:
                assert not any(num),(shp,c,num,lab);continue
            # numerator = N*Y0 + J*(Y1-Y0) + 99*station.
            one=num[labels.index((0,0,0))];E=num[labels.index((1,0,1))]-one;J=num[labels.index((0,1,0))]-one
            assert all(val==one+e*E+j*J for val,(e,j,k) in zip(num[:-1],labels))
            coeff=tuple(F(v,mass) for v in [one,E,J,99*num[-1]])
            if idx in tab:assert tab[idx]==coeff,(idx,c,coeff,tab[idx])
            tab[idx]=coeff;cold[(shp,c)]=(idx,coeff)
        assert sums==[mass]*len(profiles),(shp,sums,mass)
    return tab,cold

"""N=4, D=387, L=4: fifteen exact 221-coordinate shelves and two small integer cuts."""
from pathlib import Path
import json,hashlib,base64,gzip,sys
from fractions import Fraction as F
def import_pinned(fn,sha,name):
 data=fn.read_bytes();assert hashlib.sha256(data).hexdigest()==sha;ns={'__name__':name};exec(compile(data,name,'exec'),ns);return ns
def run(paths,encoded):
 p,h,d,b,s,wsrc,nsrc=paths
 six=(s/'verify.py').read_bytes();assert hashlib.sha256(six).hexdigest()=='e463e6aa2e7659b1d69ddb8b501c6b78567b55f0c1f19bfa53d169a3b5db50c3'
 needle=' cd=lambda n,d:';ts=six.decode();assert ts.count(needle)==1
 ts=ts.replace(needle,' return R,K,so,eq,N,D,o,ar,E,J,ell,C,U,g,I,Q0\n'+needle);ns={'__name__':'six_shelf'};exec(compile(ts,'pinned-six-shelf','exec'),ns)
 R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q0=ns['stock']((b/'verify.py').read_bytes(),[(p/k).read_bytes()for k in ('source.zip','base.py','replay.tar.gz')]+[(h/'joint.b64').read_bytes()],(d/'verify_prices.py').read_bytes(),(d/'certificates.json').read_bytes(),{})
 K.update(Dfield=D-387*o,LF=L-4*o,Nfield=N-4*o,Edata=E,saturated=g-2772*o);eq.update(('LF','saturated'))
 R['truepay']=U-N;so.add('truepay')
 # Both sets of genuine stationary triple identities are recomputed from the original 4066 raw atoms.
 sw=import_pinned(wsrc/'verify.py','d2f2cd38014959a6522aa04a6cad8e98681c271c0ad08023b9382c5f4fddadfe','ordinary-79')
 sn=import_pinned(nsrc/'verify.py','19418cce526cef772b4fff5d4435a0c002d6a85f06c2e80da62c09fbc6f397c0','native-56')
 meta=sw['load_meta'](p/'replay.tar.gz');tw,cw=sw['whole_three'](meta);tn,cn=sn['native_three'](meta);assert (len(tw),len(tn))==(79,56)
 ids={(t[0],t[1],tuple(t[2])):i for i,t in enumerate(meta['raw'])if isinstance(t,list)}
 def ordinary(i):
  shp,_,lab=meta['raw'][i];c=ids.get((shp,'C',tuple(lab)));return 344*R['atom'+str(i)]-(343*R['atom'+str(c)] if c is not None else 0*o)
 Kall=693*(344*R['atom769']-343*R['atom770']); assert cw[3,(-1,-1,1)][0]==3710 and cn[3,(-1,-1,1)][0]==3711
 Jall=693*ordinary(3710);Jn=693*R['atom3711']
 for i,(n,k,j,l,st) in tw.items():
  nm='Zord'+str(i);K[nm]=ordinary(i)-n*U-k*Kall-j*Jall-l*L-st*o;eq.add(nm)
 # In the native model E=0, so writing a term kE changes no physical equation.
 # Retain the explicit transposed k from its ordinary row for exact all-column replay.
 for i,(n,j,st) in tn.items():
  sh,_,lb=meta['raw'][i];ii=ids[sh,'W',tuple(lb)];a,k,c,l,z=tw[ii];assert (a,c,z)==(n,j,st)
  nm='nativeZ'+str(i);K[nm]=R['atom'+str(i)]-n*N-k*E-j*Jn-st*o;eq.add(nm)
 # Recover all native E coefficients from the actual 256 three-site profiles independently of the 79 ordinary rows.
 tn2,cn2=native_any(meta)
 assert len(tn2)==56;assert set(tn2)==set(tn)
 for i,(n,k,j,st) in tn2.items():assert K['nativeZ'+str(i)]==R['atom'+str(i)]-n*N-k*E-j*Jn-st*o
 return R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q0
def unroll(paths,enc):
 R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q=run(paths,enc);pf={k:json.loads(gzip.decompress(base64.b64decode(v)))for k,v in enc.items()}
 diffI={'physicalW','truepay','121all'};diffE={'ALLU','Nfield','Dfield','LF','Edata','rawC','noI','noH','noQ','CGt1','saturated'};so-={'fourFields'}|diffI;eq-=diffE
 h0=ar['G222']-2*L
 vs=[ar['G226'],F(1,2)*ar['G020'],ar['G333'],ar['G228']];xs={};hatset=set()
 for tag,rec in pf.items():
  u=4 if not tag.startswith('u') else int(tag[1]);cc=21+14*4+36*387+35*2772+35*u
  def t(i):
   a=[(i*j+24)%49-24 for j in (1,-17,-41,-26)]
   return F(1,49)*(sum((k*v for k,v in zip(a,vs)),0*o)-(i*cc%49)*o)
  ht={'360Ilow':I,'360Iup':-I,'359I':-I,'359Q':-Q,'359h':-h0,'u4t4l':t(4),'u4t4u':-t(4),'u5el':vs[1]-vs[3],'u5eu':vs[3]-vs[1]}
  for m in (4,5,6):ht['u%dt1l'%m]=t(1);ht['u%dt1u'%m]=-t(1)
  target=ht[tag];K.update(ALLU=U-u*o,rawC=C-(360 if tag.startswith('360')else 359)*o,noI=I,noQ=Q,noH=h0,CGt1=t(1)+703*o)
  x=0*o;price={'k':F(rec['v'])}
  for typ,tb,good,diffs in [('i',R,so,diffI),('e',K,eq,diffE)]:
   assert len(dict(rec[typ]))==len(rec[typ])
   for nm,cf in rec[typ]:
    c=F(cf)
    if nm in diffs:price[nm]=c;assert typ=='e'or c>0
    else:assert nm in good and(typ=='e' or c>0),(tag,nm)
    x+=c*tb[nm]
  assert len(x)==221 and target-x==price['k']*o
  xs[tag]=price;hatset.add(tag)
 assert len(hatset)==15;print('PASS fifteen complete 221-coordinate signed lifts with independent N,E,J normalization; no four-Y inequalities used')
 return xs
import json,math
from fractions import Fraction as F
from itertools import product
cd=math.ceil;fd=math.floor
spec={k:{i:F(a) for i,a in vals.items()}for k,vals in json.loads('''{"g":{"one":"573601/207","16paid":"82/207","physicalW":"637/14904","Dfield":"-1694/207","Edata":"15533/7452","LF":"-700/207","Nfield":"22045/276"},"lo":{"one":"40809/112","121all":"355/5488","16paid":"193/2744","physicalW":"17/8064","Dfield":"-197/392","Edata":"3361/4032","LF":"191/196","Nfield":"165155/21952"},"hi":{"one":"-196725/539","121all":"4247/7546","16paid":"1345/7546","physicalW":"137/5544","Dfield":"-227/49","Edata":"1315/2772","LF":"-1669/539","Nfield":"642875/15092"}}''').items()}
def val(d,x):return sum(a*x[k]for k,a in d.items())
def base(n,N,E,L,w,u,G):
 return {'one':1,'Nfield':n-4,'Dfield':N-386,'LF':L-8,'Edata':E,'16paid':u-n-16,'121all':2772-G,'physicalW':w}
def boundV(n,d,l,e,u,g,w):
 return F(1150,247)-F(164,247)*(u-n-20)-F(49,684)*w+F(3388,247)*(d-386)-F(15533,4446)*e+F(1400,247)*(l-9)-F(66135,494)*(n-4)-F(414,247)*(2772-g)
def scan_l(n,d,l,E,w):
 pay=n
 if n==4 and d>=387:pay+=4*max(0,cd(F(120000000*d+105000000*l-46900592004,83289468)))
 u=pay;out=[]
 while True:
  gg=val(spec['g'],base(n,d,E,l,w,u,2772))
  if gg>2772:break
  for g in range(2772,cd(gg)-1,-2):
   low=cd(val(spec['lo'],base(n,d,E,l,w,u,g)));hi=fd(-val(spec['hi'],base(n,d,E,l,w,u,g)))
   if boundV(n,d,l,E,u,g,w)<(16 if l==9 else 0):continue
   out.extend((u,g,c)for c in range(low,hi+1))
  u+=1
 return out
def boolcheck(cut,n,d,l,E,u,g,C):
 w=-112*E
 ext={'121all':2772-g,'Nfield':n-4,'Dfield':d-387,'Edata':E,'LF':l-4,'saturated':g-2772,'truepay':u-n,'physicalW':w,'noI':0,'noQ':0,'noH':0,'k':1}
 cfix=lambda u0:21+14*4+36*387+35*2772+35*u0
 def suff(tag):
  u0=int(tag[1])if tag.startswith('u') else 4
  tt=ext|{'ALLU':u-u0,'rawC':C-(360 if tag.startswith('360')else 359)}
  if 'CGt1'in cut[tag]:tt['CGt1']=t1+F(cbar-cfix(u0)%49,49)+703
  return val(cut[tag],tt)
 # Stage 1 uses independent diagonal h,I,Q constraints, all are actual nonnegative integers.
 il=max(0,cd(suff('360Ilow')));iu=fd(min(-suff('360Iup'),-suff('359I')))
 hu=fd(-suff('359h'));qu=fd(-suff('359Q'));vu=fd(boundV(n,d,l,E,u,g,w))
 for I,q,h0 in product(range(il,iu+1),range(qu+1),range(hu+1)):
  ext.update(noI=I,noQ=q,noH=h0)
  cc=21+14*l+36*d+35*g+21*h0+35*u;cbar=cc%49
  off=lambda j,m:F(j*cc%49-j*cfix(m)%49,49)
  aa=max(cd(suff('u%dt1l'%m)-off(1,m))for m in(4,5,6));bb=min(fd(-suff('u%dt1u'%m)-off(1,m))for m in(4,5,6))
  for t1 in range(aa,bb+1):
   tt=(cd(suff('u4t4l')-off(4,4)),fd(-suff('u4t4u')-off(4,4)))
   uu=(cd(suff('u5el')),fd(-suff('u5eu')))
   for t4,ev,v in product(range(tt[0],tt[1]+1),range(uu[0],uu[1]+1),range(16 if l==9 else 0,vu+1)):
    e=ev+v;z=4*t1-t4+e-2*v+(4*cbar-4*cc%49)//49;b=49*t1+17*e-8*z-23*v+cbar
    if min(e,z,b)>=0:
     assert b%49==(cc+17*e+41*z+26*v)%49
     return True
 return False
def scan(cut,n,d,l,E):
 cells=scan_l(n,d,l,E,-112*E)
 live=[(u,g,c)for u,g,c in cells if boolcheck(cut,n,d,l,E,u,g,c)]
 if cells:print('faces',n,d,l,E,len(cells),len(live),live if len(live)<30 else live[:3])
 return cells,live

def check388(paths,records):
 R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q=run(paths,{})
 K.update(LF=L-2*o,Dfield=D-388*o,rawC=C-358*o);eq.add('rawC')
 R['Ule5']=5*o-U;so.add('Ule5');x=ar['C339']-231*o
 def ck(tag,obj):
  a=records[tag];s=0*o
  for key,table,allowed in [('i',R,so),('e',K,eq)]:
   assert len(dict(a[key]))==len(a[key])
   for name,c in a[key]:
    k=F(c);assert name in allowed and(key=='e' or k>0);s+=k*table[name]
  k=F(a['v']);assert len(o)==221 and obj-s==k*o;print('PASS',tag,k,len(a['i']),len(a['e']));return k
 assert 5<ck('339l',x)<=-ck('339u',-x)<6
def main(paths,encoded,extra):
 cut=unroll(paths,encoded)
 assert spec['g']['16paid']>0
 # Empty scans are valid because the original affine g price is increasing strictly with U,
 # independent of 2772-g; if a starting U fails, all higher U fail.
 assert '121all' not in spec['g'];assert all(v>0 for k,v in spec['g'].items()if k=='physicalW')
 for n,d,expect in [(1,356,4),(2,365,1),(3,375,7)]:
  allraw=[];allleft=[]
  for e in range(0,n+1,2):
   for l in range(10):
    c,live=scan(cut,n,d,l,e);allraw.extend((l,e,x)for x in c);allleft+=live
  assert not allleft and len(allraw)==expect and all((l,e)==(8,0 if n==1 else 2)for l,e,_ in allraw)
 c,live=scan(cut,4,388,2,0);assert len(c)==15 and live==[(4,2772,358),(5,2772,358)]
 check388(paths,extra)
 print('PASS full N1 D356, N2 D365, N3 D375 and N4 D388 L2, both fourth no125 supports')
if __name__=='__main__':
 p=Path(sys.argv[1]);main(list(map(Path,sys.argv[2:])),json.loads((p/'certificates.b64.json').read_text()),json.loads(Path(__file__).with_name('extra.json').read_text()))
