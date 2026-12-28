"""Replay integer 016-sign prices on every explicitly regenerated exterior column."""
from pathlib import Path
from itertools import combinations
import json,runpy,sys
def check(lines,prices,make):
 n=mind=None;gaps=[];seen=set();total=0
 for line in lines:
  a=line.split()
  if a[0]=='H':
   t=tuple(map(int,a[1:7]));n=int(a[7]);H=make(*t[1:5]);assert len(H)==39 and n>=0;expected=0;continue
  assert a[0]=='F';P,N=map(int,a[1:3]);assert P&N==0 and P&1 and N&2
  label='-'.join(map(str,(*t,P,N)));assert label not in seen;seen.add(label)
  pr=prices.get(label)
  if pr is None:continue
  key,p,m,nc,g,sparse=pr
  assert tuple(key)==t and p==P and m==N and len({i for i,_ in sparse})==len(sparse) and all(type(i)is type(v)is int for i,v in sparse)
  pairs=[(i,j)for i in range(39)for j in range(i)if 2-(H[i]>>j&1)-(H[i]&H[j]).bit_count()>0];pi={pair:i+40 for i,pair in enumerate(pairs)}
  old=[60,*[14-h.bit_count()for h in H],*[2-(H[i]>>j&1)-(H[i]&H[j]).bit_count() for i,j in pairs]];cut=len(old)
  rv=lambda i:(P>>i&1)-(N>>i&1)
  rhs=old+[-4*rv(i)-(z&P).bit_count()+(z&N).bit_count()for i,z in enumerate(H)]+[8-P.bit_count(),8-N.bit_count()]
  y=dict(sparse);assert all(0<=j<len(rhs)for j in y)
  yy=[y.get(j,0)for j in range(len(rhs))];gap=-sum(x*b for x,b in zip(yy,rhs));assert gap==g and gap>0
  count=0
  for atom in a[3:]:
   mask,roles=map(int,atom.split(':'));idx=[i for i in range(39)if mask>>i&1];base=yy[0]+sum(yy[i+1]for i in idx)+sum(yy[pi[j,i]]for i,j in combinations(idx,2))
   for f in (-1,0,1):
    if roles>>(f+1)&1:
     cost=base+(f*sum(yy[cut+i]for i in idx)+yy[cut+39+(f<0)] if f else 0)
     assert cost>=0,(t,P,N,g,mask,f,cost)
     count+=1
  assert count==nc;gaps.append(gap);total+=count
 return seen,len(gaps),total,min(gaps,default=None)
if __name__=='__main__':
 table=Path(sys.argv[1]);p=Path(sys.argv[2]);pr={q.stem:json.loads(q.read_text())for q in p.glob('*.json')};make=runpy.run_path('frozlow/material.py')['make'];seen,n,c,g=check(table.read_text().splitlines(),pr,make);print('Checked exact sign prices',n,'of',len(seen),'columns',c,'min',g)
