"""Exact two-support cell algebra, and certified ceilings allowing 228. stdlib only."""
import sys,hashlib,base64,gzip,json,runpy
from pathlib import Path
from fractions import Fraction as F
from itertools import product
def identities():
 C=lambda x:x*(x-1)//2
 actual={}
 for i,j,k,l in product(range(4),repeat=4):
  ab=i+j;op=k+l;v=ab+op;ang=ab-op
  a=tuple(sorted((i,j)));r=tuple(sorted((k,l)))
  name={((0,0),(0,0)):'O0',((0,1),(0,1)):'O2',((1,1),(1,1)):'Z',((0,1),(0,0)):'K0',((0,2),(0,1)):'K1s',((1,1),(0,1)):'K1m',((1,2),(1,1)):'K2',((1,1),(0,0)):'B2',((2,2),(0,0)):'B4'}.get((a,r))
  if not name:continue
  ca=sum(map(C,(i,j,k,l)));s= i*j+k*l if ang in (1,2) else 0
  physical=v-(ang==1)-4*(name=='O2')+2*ab*op-2*ca-2*s
  assert physical==dict(O0=0,O2=0,Z=12,K0=0,K1s=4,K1m=4,K2=8,B2=0,B4=0)[name]
  actual[name]=physical
 assert len(actual)==9
 for a,r in product(range(11),range(3)):assert C(a-r)==C(a)+C(r)+r-a*r and C(a-r)>=0
def check(loader,data,books):
 identities()
 assert hashlib.sha256(loader.read_bytes()).hexdigest()=='654d8e1a92730edb55fcee0f28e639e575069bb0bd07834d5245eb5b6adb6c60'
 R,K,ar,D,vs,L,o,b,fan,old,jrows,atom=runpy.run_path(str(loader))['verify'](*data,{})
 co={'cone/'+json.dumps(lab[1],separators=(',',':')):row for book in old for lab,row,_ in book['i'] if lab[0]=='cone'}
 for k,v in vs.items():
  if k[0] in ('a','x') or k[0]=='t' and k[1] in (3,5,6,8) or k==('b',5):K[str(k)]=v
 K['no230']=ar['U230'];K['one']=o
 nr=list(product(range(11),range(3)));no=0*o;U=344*ar['U228'];E=344*693*R['atom468']
 def aug(x,i=0,p=0,z=0,ks=0,k2=0,c=0,q=None):return list(x)+[i,p,z,ks,k2,c]+([q(a,r)for a,r in nr]if q else [0]*33)
 pos={'P':aug(no,0,1),'O2':aug(no,0,0,1),'K1s':aug(no,0,0,0,1),'C':aug(no,0,0,0,0,0,1),'K2':aug(no,0,0,0,0,1),'K0':aug(b[1],-1,0,0,0,1,-4),'228rec':aug(U,0,0,0,-1,-1),'Vcap':aug(176*D-b[1]-2*b[2]-4*b[4],-2,-1,-2,42,63,-10),'L22n2':aug(2*L[22]+E,1,0,0,-1,-2,4,q=lambda a,r:-int(r==2)),'b2n2':aug(b[2],1,0,0,-1,1,4,q=lambda a,r:-int(r==2)),'onehalves':aug(-16*D,0,0,0,2,2,q=lambda a,r:int(a==1)),'D158':aug(158*o-D)}
 for j,t in enumerate(nr):pos['station/'+str(j)]=aug(no,q=lambda a,r:int((a,r)==t))
 eq={'stationA':aug(-56*D,q=lambda a,r:a),'stationR':aug(-32*D,q=lambda a,r:r),'stationXX':aug(no,-2,-1,-1,0,-2,-10,q=lambda a,r:a*r),'stationCA':aug(-2*b[4],0,0,0,-1,-1,0,q=lambda a,r:a*(a-1)//2)}
 for lab,enc in books.items():
  rec=json.loads(gzip.decompress(base64.b64decode(enc)));tot=[F(0)]*260
  for tag in ('i','e'):
   for k,w in rec[tag]:
    w=F(w);assert w and (tag=='e' or w>0)
    if tag=='e':
     if k in eq:row=eq[k]
     else:
      assert k.startswith(("['color'","('a',","('x',","('t',","('b',")) or k in ('abs18','absT','no230','one'),k
      row=aug(K[k])
    elif k in pos:row=pos[k]
    elif k.startswith('cone/'):row=aug(atom(co[k]))
    elif k.startswith('allfourth/'):row=aug(atom(jrows[k][0]))
    elif k.startswith('fan/i:'):row=aug(atom(fan[k[4:]]))
    else:
     assert k.startswith('atom') or k in ('121all','FanoCoc','rawedgebase','sid4'),k
     row=aug(R[k])
    assert len(row)==260
    for i,u in enumerate(row):
     if u:tot[i]+=w*u
  i,p,step,upper={'mix':(-4,-3,2,41278),'P':(0,-1,2,11574),'IP':(-1,-1,1,13190),'I':(-1,0,1,7660)}[lab]
  assert tot==aug(no,i,p)
  val=-F(dict(rec['e'])['one']);ub=step*(val//step);assert ub==upper,(lab,ub)
  print('PASS',lab,'221 + 39 exact coordinates,',len(rec['i']),'nonnegative rows,',len(rec['e']),'identities/constant, actual integer upper',ub)
 assert set(books)=={'mix','P','I','IP'}
 return True
if __name__=='__main__':check(Path(sys.argv[1]),[Path(z).read_bytes()for z in sys.argv[2:6]],json.loads(Path(sys.argv[6]).read_text()))
