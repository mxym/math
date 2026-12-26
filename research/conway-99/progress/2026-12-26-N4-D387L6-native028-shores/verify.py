from pathlib import Path
from fractions import Fraction as F
import hashlib,json,sys

def main(pl,pa,p0,paths,cert):
 s=(pl/'phase.py').read_bytes();assert hashlib.sha256(s).hexdigest()=='51839d2a38894a7ec878b47530cc7cb482e726e9aa2d62c35b4885c788db891d'
 tmp={'__name__':'imp'};exec(compile(s,'phase.py','exec'),tmp);ns,_=tmp['new_cuts'](paths,pa,p0)
 R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q=ns['run'](paths,{})
 K.update(Nfield=N-4*o,Edata=E,Dfield=D-387*o,LF=L-6*o,rawC=C-362*o,noI=I,noQ=Q,hcell=ar['G222']-2*L,zzcell=ar['G333'],saturated=g-2772*o)
 eq.update(('Nfield','Edata','Dfield','LF','rawC','noI','noQ','hcell','zzcell','saturated','ALLU','bbcell','eecell','vvcell'))
 S=(693*R['atom486']-24*N-2*J)/2;T2=8316*R['atom2837']
 for u,b,e,v,ob,lim in [(17,8801,2548,0,-J-S-T2,F(0)),(18,8798,2550,1,-J-S,F(-3,2))]:
  K.update(ALLU=U-u*o,bbcell=ar['G226']-b*o,eecell=ar['G020']/2-e*o,vvcell=ar['G228']-v*o)
  rr=cert[str(u)];res=0*o
  for typ,db,allowed in [('i',R,so),('e',K,eq)]:
   assert len(dict(rr[typ]))==len(rr[typ])
   for n,coef in rr[typ]:
    a=F(coef);assert n in allowed and (typ=='e' or a>0),(u,typ,n);res+=a*db[n]
  assert lim==F(rr['v']) and len(res)==221 and ob-res==lim*o
  print('PASS signed price',u,lim,len(rr['i']),len(rr['e']))
if __name__=='__main__':
 pl,pa,p0,*paths=map(Path,sys.argv[1:]);main(pl,pa,p0,paths,json.loads(Path(__file__).with_name('certificates.json').read_text()))
