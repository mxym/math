from pathlib import Path
from itertools import combinations_with_replacement
import sys,json,runpy
p=Path(__file__).resolve().parent;sys.path.insert(0,str(p));import fixed
co=runpy.run_path(str(p/'coarse.py'))['population'];di=runpy.run_path(str(p/'diamonds.py'))
def val(model,rows,z,count,nam):
 cols,ids,rhs,ine=model;R=sorted(ids,key=repr);w=[0]*len(rhs)
 for i,v in rows:
  assert 0<=i<len(R) and v;i=ids[R[i]] if nam else i;assert not w[i];w[i]=v
 assert all(w[i]<=0 for i in ine)
 err=max(0,max((sum(w[i]*a for i,a in col)-1000000*c for col,c in cols),default=0))
 n=sum(a*b for a,b in zip(rhs,w))-count*err;assert -((-n)//1000000)==z
 return len(cols)
for k,j,m,s,goal,tag in [(12,5,22,34,232,'12-22'),(11,4,19,32,96,'11-19'),(11,5,18,32,85,'11-18')]:
 H0={h for h in range(k+1)if 2*(k-h)+7*h<=2*s<=6*(k-h)+(k-1)*h};visited=set();surv=set();bnd=k+k*(k-1)//2;C=0
 for ns,z,w in json.loads((p/f'{tag}-co.json').read_text()):
  h=ns[1];assert ns==[k-h,h] and h in H0 and h not in visited;visited.add(h)
  C+=val(co(k,j,m,s,(7,),ns),w,z,bnd,False)
  if z<goal:surv.add(h)
 assert visited==H0;frames=di['group_frames'](k,j);need={fr for fr in frames if fr[0]in surv};seen=set();left=set()
 for f in p.glob(f'{tag}-h*u*.json'):
  for fr,z,w in json.loads(f.read_text()):
   fr=tuple(fr);assert fr in need and fr not in seen;seen.add(fr);C+=val(di['population'](k,j,m,s,7,fr),w,z,bnd+m,True)
   if z<goal:left.add(fr)
 assert seen==need
 if tag=='12-22':
  assert left=={(5,2,0)};fr=next(iter(left));A,H=frames[fr];sites=[v for v in A if v in H and (v^1)not in A];assert len(sites)==2;vvset=set();minimum=10**8
  for vv,z,w in json.loads((p/'12-22-fixed.json').read_text()):
   vv=tuple(vv);assert vv not in vvset;vvset.add(vv);fixed.FIXED.clear();fixed.FIXED.update(zip(sites,vv));C+=val(fixed.population(k,j,m,s,7,fr),w,z,bnd+m,True);assert z>=goal;minimum=min(minimum,z)
  assert vvset==set(combinations_with_replacement(range(7,k),2))and minimum==940
 else:assert not left
 print(tag,'coarse',len(visited),'refined',len(need),'fixed',15 if tag=='12-22' else 0,'columns',C,'P >=',goal,'IMPOSSIBLE'if goal>m*(m-1)//2 else 'OK')
print('PASS complete orbit and marked degree coverage.')
