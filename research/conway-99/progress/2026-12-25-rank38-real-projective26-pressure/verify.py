from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
import sys,json,gzip,base64,hashlib,importlib.util
def main():
 loc=Path(__file__).resolve().parent;atlas,src,preced=map(Path,sys.argv[1:])
 z=src.read_bytes();assert hashlib.sha1(b'blob '+str(len(z)).encode()+b'\0'+z).hexdigest()=='2b5cb49495c2a15f477f313c1927becf56534f7c'
 sp=importlib.util.spec_from_file_location('chart',src);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
 m.FZ=m.BZ=False;m.assume10=True;m.ms20=None;m.obj='24'
 R,K,(ar,D,N,a,b,x,vs,L,o),_=m.cone(atlas,0,F(0))
 g=ar['G121'];B=ar['G337'];T=L[26]-4*g;M=L[26]+B
 package=json.loads(gzip.decompress(base64.b64decode((loc/'duals.json.gz.b64').read_text())))
 def rows(d0,l0):
  k=K.copy()
  if d0:
   k['no16']=D;k['aZero10']=a[10]
   for j,z in b.items():k['bzero'+str(j)]=z
   for j,z in x.items():k['xzero'+str(j)]=z
  if l0:k['No24']=L[24];k['aZero6']=a[6]
  for (s,j),z in vs.items():
   if isinstance(s,tuple) and(d0 and 16 in s or l0 and 24 in s):k['boxzero'+str((s,j))]=z
   if d0 and s=='obl':k['mixedzero'+str((s,j))]=z
  return k
 keys=[('free-DL100x300',0,0,M+100*D+300*L[24],9821),('free-DL300x1000',0,0,M+300*D+1000*L[24],11300),('capfreeD3',0,0,D+3*L[24],17),('capLLD',0,1,D,184),('capDLD',1,0,L[24],24)]
 assert set(package)=={v[0]for v in keys}
 for key,d0,l0,target,floor in keys:
  k=rows(d0,l0);c=package[key];seen=set();p=F(0);t=o*0;cnt=Counter()
  for rr,s,w in c['rows']:
   w=F(w);assert (rr,s)not in seen;seen.add((rr,s));cnt[rr]+=1
   if rr=='i':
    assert w>0
    if s=='Mcap':p=w
    else:t+=w*R[s]
   else:assert rr=='e';t+=w*k[s]
  h=F(c['value']);assert len(t)==221 and h+floor*0>floor and h<floor+1
  assert t==target+p*M-(h+8428*p)*o
  if key.startswith('cap'):assert p>0
  print(key,'prices',cnt,'value',h,'Mcap-restored',p,flush=True)
 c=json.loads(preced.read_text());k=rows(1,1);t=o*0;paid={};seen=set()
 for rr,s,w in c['rows']:
  assert (rr,s)not in seen;seen.add((rr,s));w=F(w)
  if rr=='i':assert w>0;t+=w*R[s]
  else:
   assert rr=='e'
   if s in ('noB','noG'):paid[s]=-w
   else:t+=w*k[s]
 v=F(c['value']);p,q=paid['noB'],paid['noG']
 assert t==T+p*B+q*g-v*o and 0<p<1 and 0<q<4 and 11362<v<11363
 print('two absent',v,'B,g penalties',p,q,flush=True)
 # Physical station coefficients for one complete 121 reflection pair.
 # 0,1 are its positive edge; 2,3,4 and 5,6,7 form the two dark triples.
 adj=lambda i,j:({i,j}=={0,1} or(2<=min(i,j)<=4 and 5<=max(i,j)<=7 and max(i,j)-min(i,j)!=3))
 marks=[[int(i==j)for j in range(8)]for i in range(5)]+[[int(j in(0,1))-int(j==i)for j in range(8)]for i in range(5,8)]
 count=Counter();bad=Counter()
 for a,b in combinations(marks,2):
  c=[i-j for i,j in zip(a,b)]
  sq=sum(c[i]*c[j]*(21*(i==j)+2-7*adj(i,j))for i in range(8)for j in range(8))
  site=[3*c[i]-sum(c[j]*adj(i,j)for j in range(8))for i in range(8)]
  count[sq//2]+=1
  if max(map(abs,site))>=3:bad[sq//2]+=1
 assert count=={21:18,28:7,35:3} and bad=={21:18,28:1,35:3}
 print('one 121 pair all 28 chords',dict(count),'proved non-unit-difference at named sites',dict(bad))
if __name__=='__main__':main()

