#!/usr/bin/env python3
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,sys
import gzip,itertools,tarfile
def atlas(rawtar):
 from itertools import permutations
 from fractions import Fraction as Q
 def floor_solve(matrix,b):
  m=[list(map(Q,u))+[Q(x)] for u,x in zip(matrix,b)];n=len(m)
  for i in range(n):
   a=next(k for k in range(i,n)if m[k][i]);m[a],m[i]=m[i],m[a]
   r=m[i][i];m[i]=[x/r for x in m[i]]
   for j in range(n):
    if i!=j:
     r=m[j][i];m[j]=[v-r*w for v,w in zip(m[j],m[i])]
  return [-int(v[-1]//1) for v in m]
 def key(a,sg,edge):
  E=[[0,int(edge in (1,2)),0],[int(edge in (1,2)),0,int(edge==2)],[0,int(edge==2),0]]
  G=[[1,1,1,-9]]+[[3 if i==j else -E[i][j] for j in range(3)]+[1] for i in range(3)]
  *v,h=floor_solve(G,[a,*sg]);b=a+sum(v)
  dt=23*sum(t*t for t in v)+2*sum(t*(7*z+2*a)for t,z in zip(v,sg))+2*sum(v[i]*v[j]*(2-7*E[i][j])for i in range(3)for j in range(i))
  return [b-9*h,28+dt-22*b*h+99*h*h,*[sg[i]+3*v[i]-sum(E[i][j]*v[j]for j in range(3))+h for i in range(3)]]
 with tarfile.open(fileobj=__import__('io').BytesIO(rawtar),mode='r:gz') as t:
  ix=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
 for edge,i,want in [(1,1913,[-6,86,2,2,3]),(2,2837,[-6,72,2,1,2])]:
  assert min(key(0,[s]*3,edge)for s in (-1,1))==want
  assert ix[i]==['T'+str(edge),'C',want]
 assert 693*(99-2-2*13+1)==49896 and 99*(14*13//2-7)==8316

def stock(src,args,old,oldcert,cert):
 atlas(args[2])
 assert hashlib.sha256(src).hexdigest()=='b8d558157885cbe330a2bee27a038225ba89b2d723faf1cb927169b9b6660901'
 src=src.decode();key='    seen=set()';assert src.count(key)==1
 src=src.replace(key,'    return R,K,so,eq,rows,N,D,o,ar,E,J\n'+key)
 ns={'__name__':'nine_parent'};exec(compile(src,'pinned-parent','exec'),ns)
 R,K,so,eq,rows,N,D,o,ar,E,J=ns['verify'](*args,old,oldcert,[])
 for key in ('Ylo','upperIso','holes'):R[key]=rows[key];so.add(key)

 eq.update(('Nfield','Dfield','Edata'))
 K.update(Nfield=N-4*o,Dfield=D-380*o,Edata=E)
 L=ar['G014']/2;R['Lc14']=14*o-L;so.add('Lc14')
 W=49896*R['atom1913']+16632*R['atom2837'];objective=264*N+20*J-W
 total=0*o
 for typ,keys,source in [('i',so,R),('e',eq,K)]:
  assert len(dict(cert[typ]))==len(cert[typ])
  for k,t in cert[typ]:
   w=F(t);assert k in keys and (typ=='e' or w>0);total+=w*source[k]
 bound=F(320328,637);assert len(o)==221 and F(cert['v'])==bound and objective-total==bound*o
 # Restore the marked affine summands instead of assuming the base point.
 assert F(dict(cert['i'])['Lc14'])==F(7200,91)
 for k,v in [('Dfield',-F(17424,91)),('Nfield',F(1190430,637)),('Edata',F(634,13))]:
  assert F(dict(cert['e'])[k])==v
 # D381,E=0: use the D-slope of the previously published five ex-post prices.
 assert F(121337,11334)+2*F(56749,5667)<31
 assert 381000000+19*130200+(19-8)*744792>390861061
 assert F(47893,11334)+2*F(56749,5667)+(18-13)*F(854,5667)<26
 assert 381000000+18*130200+(18-7)*744792>390861061
 assert bound>0 and bound-3*F(7200,91)-F(17424,91)>0
 print('PASS original 221 coordinates:',len(cert['i']),'positive,',len(cert['e']),'signed. D380 impossible; D381,E=0 impossible.')
if __name__=='__main__':
 if len(sys.argv)!=7:raise SystemExit('usage: verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py')
 h=Path(sys.argv[5]);stock(Path(sys.argv[6]).read_bytes(),[Path(x).read_bytes()for x in sys.argv[1:5]],(h/'verify_prices.py').read_bytes(),(h/'certificates.json').read_bytes(),json.loads((Path(__file__).resolve().parent/'certificates.json').read_text()))
