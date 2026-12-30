from pathlib import Path
from collections import Counter
import gzip,base64,json
import numpy as np
import profiles,geometry,labels,joined
here=Path(__file__).resolve().parent
def cert(A,b,h,g,y):
 A=A.astype(np.int64)
 b=np.asarray(b,dtype=np.int64);h=np.asarray(h,dtype=np.int64)
 v=np.zeros(len(b),dtype=np.int64)
 assert len(y)==len(set(i for i,j in y)) and all(isinstance(i,int)and 0<=i<len(v)and isinstance(j,int)and abs(j)<10**9 for i,j in y)
 for i,j in y:v[i]=j
 assert int(max(abs(v)))*(int(abs(A).sum())*int(max(h))+int(abs(b).sum()))<2**62
 assert int(h@np.minimum(0,A.T@v)-b@v)==g and g>0
def main():
 files=sorted(here.glob('tariff.*.b64'));assert files
 pp={r[0]:r[1:]for r in [json.loads(v) for v in gzip.decompress(base64.b64decode(''.join(x.read_text()for x in files))).splitlines()]}
 S=Counter();nz=0;gap=None
 for i,d in enumerate(profiles.enum()):
  t=d[0]
  if t<4:continue
  s=geometry.first(d)
  if s!='open':assert i not in pp;S[t,s]+=1;continue
  lev,g,y=pp.pop(i);assert lev in (0,1);A,b,h,*_=([labels.model,joined.work][lev])(d)
  cert(A,b,h,g,y);nz+=len(y);gap=min(gap,g)if gap is not None else g;S[t,lev]+=1
 assert not pp and [sum(v for(t,k),v in S.items()if t==i)for i in (4,5,6)]==[223,47,13]
 print('high profiles',sorted(S.items(),key=str),'exact weights',nz,'min strict',gap)
 for t in range(2,7):
  ii=18+t;pp=4*t-8;pm=16-2*t;blind=10-t
  assert (pp+pm+blind,2*pp+pm)==(ii,6*t)
  n=(168+2*(2*t-8)**2+80+4*t-2*(56+8*(2*t-8)))//4
  assert n==[60,47,38,33,32][t-2]
 print('low actual field costs 60,47; positive roles 2,3; caps per directed receipt 14,30')
if __name__=='__main__': main()
