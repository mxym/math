from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,json,gzip,base64
def main(paths,pa,p0,pl,cert):
 src=(pl/'phase.py').read_bytes();assert hashlib.sha256(src).hexdigest()=='51839d2a38894a7ec878b47530cc7cb482e726e9aa2d62c35b4885c788db891d'
 tmp={'__name__':'L5'};exec(compile(src,'L5-phase','exec'),tmp);ns,cut=tmp['new_cuts'](paths,pa,p0)
 # Same 15+2 original signed certificates, retaining all integer solutions instead of the first.
 s=(pa/'verify.py').read_text();f=s[s.index('def boolcheck('):s.index('def scan(cut')]
 f=f.replace('def boolcheck(','def states(')
 p=' for I,q,h0 in product';assert f.count(p)==1
 f=f.replace(p," ext2=ext|{'Dfield':d-388,'LF':l-2,'rawC':C-358,'Ule5':5-u}\n ubc=fd(-val(cap['339u'],ext2));lbc=cd(val(cap['339l'],ext2))\n"+p)
 p='  ext.update(noI=I,noQ=q,noH=h0)';assert f.count(p)==1
 f=f.replace(p,'  if not lbc<=I+q+n+E<=ubc:continue\n'+p)
 assert f.count('     return True')==f.count(' return False')==1
 f=f.replace('     return True','     yield (I,q,h0,b,e,z,v,t1,t4,ev)').replace(' return False',' return')
 exec(compile(f,'all integer lifts','exec'),ns)
 st={};rows=[]
 for u,g,c in ns['scan_l'](4,387,6,0,0):
  a=list(ns['states'](cut,4,387,6,0,u,g,c))
  if a:st[u,g,c]=len(a);rows +=[(u,x)for x in a]
 assert st=={(16,2772,362):14,(17,2772,362):9,(18,2772,362):9,(19,2772,362):8,(20,2772,362):8} and len(rows)==48
 cells=[(u,t)for u,t in rows if not(1-u+4*2772+3*t[2]+t[3]+2*t[4]+t[5])%7]
 assert len(cells)==8
 R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q=ns['run'](paths,{})
 K.update(LF=L-6*o,Dfield=D-387*o,rawC=C-362*o,noI=I,noQ=Q)
 eq.update(('LF','rawC','noI','noQ'))
 # The theta bound on +++ two-edge triples is NOT needed by any of the six certificates.
 R['truepay']=U-N-12*o
 fixed=['hcell','bbcell','eecell','zzcell','vvcell']; forms=[ar['G222']-2*L,ar['G226'],ar['G020']/2,ar['G333'],ar['G228']]
 tests=[(0,[0,3,4],2,-1),(1,[0,3,4,2],1,1),(2,[0,3,4,2],1,1),(4,[0,3],4,-1),(6,[0,3],4,-1),(7,[0],3,1)]
 assert len(cert)==len(tests)
 for ic,hist,j,sgn in tests:
  u,nums=cells[ic];i,q,h,b,e,z,v,*_=nums;assert i==q==0
  val=[h,b,e,z,v];K['ALLU']=U-u*o
  for nm,ob,w in zip(fixed,forms,val):K[nm]=ob-w*o
  good=eq|{'ALLU'}|{fixed[j]for j in hist};rr=cert['c'+str(ic)+fixed[j]];res=0*o
  for typ,tb,allowed in [('i',R,so),('e',K,good)]:
   assert len(dict(rr[typ]))==len(rr[typ])
   for name,a in rr[typ]:
    a=F(a);assert name in allowed and (typ=='e' or a>0),(ic,name);res+=a*tb[name]
  m=F(rr['v']);assert len(res)==221 and sgn*forms[j]-res==m*o and m>sgn*val[j]
  print('PASS removed cell',ic,sgn*val[j],'<',m,'multipliers',len(rr['i']),len(rr['e']))
 for k in reversed([t[0]for t in tests]):del cells[k]
 assert cells==[(17,(0,0,0,8801,2548,0,0,-705,-270,2548)),(18,(0,0,0,8798,2550,0,1,-705,-271,2549))]
 print('PASS N4 D387 L6: U/g/C five shelves, 48 full scalar states -> 8 -> 2. Both G333=0 and h=I=Q=0.')
if __name__=='__main__':
 pl,pa,p0,*paths=map(Path,sys.argv[1:]);c=json.loads(Path(__file__).with_name('certificates.b64.json').read_text());main(paths,pa,p0,pl,{k:json.loads(gzip.decompress(base64.b64decode(v)))for k,v in c.items()})
