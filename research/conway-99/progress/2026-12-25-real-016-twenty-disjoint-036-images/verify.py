from pathlib import Path
import json,sys
from itertools import product,combinations
from shortcones import measure as strict
here=Path(__file__).resolve().parent
D=next(p for p in sorted(here.parent.iterdir())if (p/'profiles.py').is_file() and (p/'cones.py').is_file() and (p/'cores.py').is_file() and (p/'prices.json').is_file() and 'neutral' in json.loads((p/'prices.json').read_text()))
sys.path.insert(0,str(D))
from verify import roots
from labels import frames
from palette import cases
from profiles import profiles
from cones import measure
from cores import run
def stock(data,key):
 a,g,fs,Q,R=data;a=a[:]
 F0,F1=(sorted(i for i,y in enumerate(f)if y>0)+sorted(i for i,y in enumerate(f)if y<0)for f in fs)
 Y=sorted(set(F1)-set(F0)-set(R))
 for v,m in zip(Y,key):
  for j,i in enumerate(F0):
   if m>>j&1:a[v]|=1<<i;a[i]|=1<<v
 L=[]
 for t in range(2):
  ff,S=profiles(a,g,fs,Q,R,t,True)
  L.append([s for s,ds in S])
 return L

def main():
 # Verify without the former terminal 444-color prices.
 price=json.loads((D/'prices.json').read_text()); ks=list(frames()); assert len(ks)==76
 rr=roots(); tracks=checked=ncols=0;last=[]
 for ids,*data in cases(frames,rr):
  b,u,v,h=ids
  if (u,v,h)!=(0,0,0):continue
  _,ls=run(data);opts={','.join(map(str,m)):m for m,ok in ls.items()if ok}
  assert opts.keys()==price['neutral'][b].keys()
  for s,k in opts.items():
   tracks+=1;pr=price['neutral'][b][s]
   if pr[0]==-1:
    checked+=1;ncols+=measure(data,k,pr,False)
   else:
    assert b==9 and pr==[0,None];last.append((data,k))
 assert (len(last),tracks,checked,ncols)==(1,54,53,62508)
 data,k=last[0];L=stock(data,k);assert list(map(len,L))==[5,5]
 table=[p for i in range(5)for p in json.loads((here/('price'+str(i)+'.json')).read_text())]
 assert len(table)==25
 new=sum(strict(data,k,p,False,stocks)for p,stocks in zip(table,product(*L)))
 deck=(53,77,83,106,154,166,169,212)
 for rows in (deck,[sum(((x>>i)&1)<<j for j,x in enumerate(deck))for i in range(8)]):
  pairs=[(a,b) for a,b in combinations(rows,2) if (a&b).bit_count()==2];assert len(pairs)==20
  for a,b in pairs:
   rr=255^(a|b);assert rr.bit_count()==2 and sum((r&rr)==rr for r in rows)==2 and sum(not(r&rr) for r in rows)==2
 print('PASS 76 signed green frames, 16 orbits, 54 reciprocal cores; 53 neutral prices /',ncols,'columns plus 5 x 5 actual neutral footprint prices /',new,'columns. At most one green partition per physical 036, at most 20 partitions per physical 016.')
if __name__=='__main__':main()
