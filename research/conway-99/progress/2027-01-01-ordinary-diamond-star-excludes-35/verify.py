import json,runpy
from pathlib import Path
p=Path(__file__).resolve().parent
co=runpy.run_path(str(p/'coarse.py'))['population'];d=runpy.run_path(str(p/'diamonds.py'));fine=d['population'];k,j,m,s=12,5,23,35
def check(model,price,record,mass,named):
 cols,ids,rhs,ine=model;w=[0]*len(rhs);keys=sorted(ids,key=repr)
 for i,v in price:
  assert 0<=i<len(w) and v;u=ids[keys[i]] if named else i;assert w[u]==0;w[u]=v
 assert all(w[i]<=0 for i in ine)
 ex=max(0,max((sum(w[i]*a for i,a in col)-1000000*c for col,c in cols),default=0))
 n=sum(x*y for x,y in zip(w,rhs))-ex*mass
 assert -((-n)//1000000)==record
 return len(cols)
upper=m*(m-1)//2
coarse=json.loads((p/'coarse.json').read_text());seen=set();remaining=set()
for b,z,w in coarse:
 h=b[1];assert b==[k-h,h] and h not in seen;seen.add(h)
 check(co(k,j,m,s,(7,),b),w,z,k+k*(k-1)//2,False)
 if z<=upper:remaining.add(h)
assert seen=={h for h in range(k+1)if 2*(k-h)+7*h<=2*s<=6*(k-h)+(k-1)*h} and remaining=={5,6}
frames={t for t in d['group_frames'](k,j) if t[0] in remaining};seen=set();mm=10**8;C=W=0
for f in sorted(p.glob('h*u*.json')):
 for fr,z,w in json.loads(f.read_text()):
  fr=tuple(fr);assert fr in frames and fr not in seen;seen.add(fr);assert z>upper
  C+=check(fine(k,j,m,s,7,fr),w,z,k+k*(k-1)//2+m,True);W+=len(w);mm=min(mm,z)
assert seen==frames and len(frames)==17 and mm==1556
print('coarse covers',len(coarse),'high populations, remaining 5/6; diamond frames',len(frames),'columns',C,'terms',W,'minimum lower',mm,'>',upper,'PASS')
