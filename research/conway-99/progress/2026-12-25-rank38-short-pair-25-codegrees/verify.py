from model import *
from pathlib import Path
import json
prices=json.loads(Path(__file__).with_name('prices.json').read_text())
expected={(r,sc,f,t,m)for r in(7,10,11,14,15,16,17,18)for sc in(['all','blind']if r in(10,11)else['all'])for f,t in powers(r)for m in(['flat']if(10-r)%7==0 else ['zero','quad']if r in(11,18)else['quad'])}
done={}
for v in prices:
 r,sc,f,t,m,k=[v[x]for x in('r','scope','dim','typ','mode','cap')];key=r,sc,f,t,m
 assert key in expected and key not in done
 D,V,q,cs,S=model(r,sc,f,t,m)
 u=F(0);w=[F(0)]*(len(cs)-1)
 for tag,c in v['coeff']:
  assert isinstance(c,int)and c>0
  assert (tag[0]=='g' and m=='zero')or(tag[0]=='c'and tag[1:]==[7])or(tag[0]=='f'and m!='zero')or(tag[0]=='s'and m=='quad'and len(tag)==10)
  a,b=unitrow(r,f,t,m,q,cs,S,tag);u+=c*b
  w=[p+c*x for p,x in zip(w,a)]
 assert min(w)>0 and int(1+u/min(w))==k
 done[key]=k
assert set(done)==expected
def cap(r,sc):return max(sum(v for(r1,sc1,f1,t1,m),v in done.items()if(r1,sc1,f1,t1)==(r,sc,f,t))for f,t in powers(r))
rs=(7,10,11,14,15,16,17,18)
assert [cap(r,'all') for r in rs]==[142,274,316,396,174,161,164,171]
assert cap(10,'blind')==19 and cap(11,'blind')==42 and done[(14,'all',3,1,'quad')]==106
assert [height(10,h,g)for h,g in ((0,4),(3,4),(4,4))]==[None]*3 and height(11,4,4) is None
assert all(isinstance(k,int)and k>=0 for k in done.values())
print('PASS: 14 exact real/finite angle prices, all 8 short codegrees, two blind prices, physical zero sectors and graphwide 396 Q ceiling.')
