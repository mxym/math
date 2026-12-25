"""Independent integer certificate replay: no optimizer or nonstandard package."""
from stations import *
from pathlib import Path
import json
def main():
 assert len(D)==28 and len(list(masks()))==79
 a=list(skel());assert len(a)==575
 assert Counter(hoff(*k[-2:])for k in a)=={4:369,11:126,-3:56,-10:24}
 data=json.loads(Path(__file__).with_name('prices.json').read_text());ds={j:(n,z)for j,n,z in data}
 assert len(data)==len(ds)==449 and set(ds)=={j for j,k in enumerate(a)if hoff(*k[-2:])<=10}
 nc=0
 for j,(n,z)in ds.items():
  cols,br,ub=array(*a[j]);assert len(cols)==n
  assert all(str(int(i))==i and 0<=int(i)<len(br)and type(q)is int for i,q in z.items())
  y=[z.get(str(i),0)for i in range(len(br))];assert all(not u or q>=0 for q,u in zip(y,ub))
  assert sum(x*q for x,q in zip(br,y))<0
  for c in cols:assert sum(y[i]*x for i,x in c)>=0
  nc+=n
 print('PASS: 28 split masks, 79 triples; 575 actual Fano-board necessities. Hoffman rejects 126; 449 strictly negative integer RHS prices and',nc,'nonnegative station columns exclude the rest. No five-record physical tuple exists in the stated chart.')
if __name__=='__main__':main()
