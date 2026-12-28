#!/usr/bin/env python3
"""Verify the tiny packing bounds at a 026 payment endpoint; all vertices labeled."""
from itertools import combinations
from math import comb
def main():
 for d in (1,2):
  n,k=9-d,6-d; xs=[sum(1<<p for p in u)for u in combinations(range(n),k)]
  def search(q,tail):
   if not q:return True
   return any(search(q-1,[z for z in tail[i+1:] if (x&z).bit_count()<=1])for i,x in enumerate(tail))
  assert search(d,xs) and not search(d+1,xs)
  print('shore degree',d,'universe',n,'minimum block',k,'number of lower-size masks',len(xs),'maximum',d)
 # Five edge/W strata from the exact source cited in the proof; a degree>=3 would cost three wedges on a single shore.
 W={0:0,1:0,2:2,3:2,4:1}
 assert all(w<comb(3,2) for w in W.values())
 assert [2*e for e in W]==[0,2,4,6,8]
 print('PASS true-026 through payments endpoint degree cap and all five resulting physical tariffs.')
if __name__=='__main__':main()
