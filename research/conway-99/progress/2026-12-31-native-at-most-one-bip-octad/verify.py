"""Pure integer prices for disjoint B octads on sixteen native labels."""
from pathlib import Path
import sys,json,hashlib
from collections import Counter
here=Path(__file__).resolve().parent
src=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/'2026-12-31-native-bip-octads-disjoint'
for file,want in {
'domain':'25b0675c9008a7a2c6d7d73059b4a7ec874ae288f517818675ab0c196d1322b4',
'full':'5f637143e7ce86b5a181b633a9e553c840a52f9e60bb9ec520d4090a529c8648',
'exact':'da4343700e22efbddd19263d0cc06efa4067e2b908f9c5b0ae00c470c28ace98',
'printer':'1b01442d082514c0daf5f6d011d76a4a71b80449fc181dfb133e786e8e829a32'}.items():
 assert hashlib.sha256((src/(file+'.py')).read_bytes()).hexdigest()==want
sys.path.insert(0,str(src))
from printer import phases,charts,make,problem,build
assert __debug__
s=(0,0)
assert sum(1 for t in phases(*s))==22
st=make(s)[2]; (_, _),(v,w)=st
K=build(s)[0];prices=json.loads((here/'disjointB.json').read_text())
stats=Counter();terms=ncols=0;gaps=[]
for i,(ms,h) in enumerate(charts(s)):
 stats['charts']+=1
 aL=ms[:3].count(v);aR=ms[3:].count(w);a=aL+aR
 tw=sum((m&w).bit_count() for m in ms[:3])+sum((m&v).bit_count() for m in ms[3:])
 if ms[:3].count(w)+ms[3:].count(v) or max(aL,aR)>1 or tw%2 or a not in (1,2) or a-1-tw//2<0:
  stats['moment']+=1;continue
 p=problem(s,i)
 if p is None:stats['Gram']+=1;continue
 M,b,cols=p
 assert cols and len(M)==len(b)
 # No root among the six is empty on the first word.
 f=[int(K[j]==0) for j,t in cols]
 M.extend([f,[-u for u in f]])
 b.extend([a-1-tw//2,-max(0,a-2-tw//2)])
 ps=prices.pop(str(i));z=0;values=[0]*len(cols)
 for row,wg in ps:
  assert type(row)==type(wg)==int and 0<=row<len(M) and wg>0
  assert len(M[row])==len(values)
  z+=b[row]*wg;values=[x+wg*y for x,y in zip(values,M[row])]
 gap=93*min(0,min(values))-z
 assert gap>0
 stats['prices']+=1;gaps.append(gap);terms+=len(ps);ncols+=len(cols)
assert not prices and stats==dict(charts=163,moment=132,Gram=12,prices=19)
print('PASS',stats,'strict terms',terms,'physical columns',ncols,'minimum exact gap',min(gaps))
