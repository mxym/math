"""Rebuild inequalities for possible all-exterior midpoint words. Integer arithmetic only."""
from pathlib import Path
from collections import defaultdict
import json,sys
sid,ix=map(int,sys.argv[1:3]);stem=f'{sid}-{ix}'
rays=json.loads(Path('h2-rays.json').read_text())[str(ix)]
D=list(map(int,Path('deckinput_full.txt').read_text().splitlines()[3+ix].split()));hh=D[:8]
G=[sum(1<<(j+8)for j,a in enumerate([43,86,89,101,149,172,178,202])if a>>i&1)for i in range(8)]+[43,86,89,101,149,172,178,202]
A=[gg|sum(((m>>i)&1)<<(16+j)for j,m in enumerate(hh))for i,gg in enumerate(G)]+hh
masks=sorted([11730,14802,7850,11670,29289,14682,30810,29259,30795]);masks=[masks[i] for i in [(0,1,4,5,8),(0,2,3,6,7)][sid]]
ms=sorted(set(D[8:])|{0});index={m:i for i,m in enumerate(ms)}
p=[(i,j)for i in range(16,24) for j in range(i)];pc=int.bit_count
b=[*[14-pc(m)for m in hh],*[4]*8,*[2-(A[i]>>j&1)-pc(A[i]&A[j])for i,j in p],*[-(pc(m)-2*pc(m&s))//2 for m in hh for s in masks]]
dd=[]
for row in Path('field5mask-'+stem+'.dat').read_text().splitlines():
 m,c,h=map(int,row.split());code=index[m]*243+c;v=m|(h<<16);hh0=[(h>>j)&1 for j in range(8)];z=[(c//3**j)%3-1 for j in range(5)]
 x=[*hh0,*[t*int(m==0)for t in hh0],*[(v>>i)&(v>>j)&1 for i,j in p],*[a*y for a in hh0 for y in z]]
 dd.append((code,[i for i,v in enumerate(x)if v==1],[i for i,v in enumerate(x)if v==-1]))
fn=Path('tar5-'+stem+'.txt');f=fn.open('w');na=0
for ray in rays:
 w=[0]*len(b)
 for i,v in ray:w[i]=v
 rhs=sum(v*a for v,a in zip(w,b));lo={}
 for i,plus,minus in dd:
  val=sum(w[i]for i in plus)-sum(w[i]for i in minus);lo[i]=min(lo.get(i,val),val)
 ll=[(i,-lo[i])for i in sorted(lo)if lo[i]];print(rhs,len(ll),*(str(i)+' '+str(v)for i,v in ll),file=f);na+=1
f.close();print('reconstructed exact conditional word prices',ix,na,len(dd),flush=True)
