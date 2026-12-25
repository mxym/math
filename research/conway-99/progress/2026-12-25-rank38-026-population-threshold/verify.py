from fractions import Fraction as F
from collections import Counter
import hashlib,importlib.util,json,sys
from pathlib import Path
from itertools import product
def blob(path):
 z=path.read_bytes();return hashlib.sha1(b"blob "+str(len(z)).encode()+b"\0"+z).hexdigest()
def main():
 loc=Path(__file__).resolve().parent
 atlas,base,old=map(Path,sys.argv[1:])
 assert blob(base)=="2b5cb49495c2a15f477f313c1927becf56534f7c"
 sp=importlib.util.spec_from_file_location('chart',base);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
 prices=json.loads(old.read_text())
 def run(qq,price):
  m.FZ=m.BZ=m.assume10=True;m.ms20=213 if qq==20 else None;m.obj=str(qq)
  R,K,aux,target=m.cone(atlas,0,F(0));ar,D,N,a,b,x,vs,L,o=aux
  price0={k:F(v) for k,v in price['rows']};v=F(price['value']);add=target*0
  assert len(price0)==len(price['rows'])
  for k,w in price0.items():
   if k in K:assert k.startswith("['color'")or k in ('Babs','Fabs');add+=w*K[k]
   else:assert w>0;add+=w*R[k]
  assert add==target-v*o
  T=L[26]-4*ar['G121'];g=ar['G121'];V=vs[((16,26,30),0)]
  cz=-price0['Fabs'];cb=-price0['Babs'];p=price0['true/eq26'];ce=price0['17known']+19*price0['17pairs']
  assert R['true/eq26']==302*L[26]-a[5] and R['17known']==17*D-a[10] and p>0
  for u,n,h in [(48,216,0),(22,73,1)]:
   ct=cz-(302-u)*p;cg=4*cz-(1208-n)*p
   assert min(ct,cg,cb,ce)>0
   newrow=u*T+n*g+h*V-a[5]
   assert add+cz*K['Fabs']+cb*K['Babs']+p*(newrow-R['true/eq26'])==target+ct*T+cg*g+cb*ar['G337']+p*h*V-v*o
   print('price',qq,u,'b,B,T,g,eta,V',*[str(z) for z in [v,cb,ct,cg,ce,h*p]],flush=True)
   if qq==24 and u==22:assert 3642<v/ct<=3643
 for qq,price in zip([20,24],prices):run(qq,price)
 m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24'
 R,K,(ar,D,N,a,b,x,vs,L,o),_=m.cone(atlas,0,F(0))
 g=ar['G121'];T=L[26]-4*g
 K.update(no16=D,noB=ar['G337'],noG=g)
 for t,z in b.items():K['bzero'+str(t)]=z
 for t,z in x.items():K['xzero'+str(t)]=z
 for (tr,k),z in vs.items():
  if isinstance(tr,tuple)and set(tr)&{16,24}:K['boxzero'+str((tr,k))]=z
  if tr=='obl':K['mixedzero'+str((tr,k))]=z
 K['aZero6']=a[6]
 def verify_file(fname,target,lo):
  cc=json.loads((loc/fname).read_text());seen=set();geo=T*0;cnt=Counter()
  for s,k,c in cc['rows']:
   assert(s,k)not in seen;seen.add((s,k));w=F(c);cnt[s]+=1
   if s=='i':assert w>0;geo+=w*R[k]
   else:assert s=='e';geo+=w*K[k]
  v=F(cc['value']);assert len(T)==221 and v*o+geo==target and lo<v<lo+1
  return cnt,v
 cnt,v=verify_file('T.json',T,11362)
 n2,v2=verify_file('excess.json',16*D+18*N+2*T+ar['G337']-55440*o,32099)
 print('PASS true pruned repeat demand ≥32100',n2,v2,flush=True)
 ff=sum(sum(y*y for y in x)%7==5 for x in product(range(7),repeat=6))//2
 assert ff==8428
 print('PASS all 221; rows',cnt,'true-unit 026 bound',v,'directions',ff,'forced excess',11363-ff,flush=True)
if __name__=='__main__':main()

