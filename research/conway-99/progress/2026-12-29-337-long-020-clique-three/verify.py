#!/usr/bin/env python3
"""Exact verification, Python 3.10+ standard library only."""
import json,zlib,base64
from pathlib import Path
from itertools import combinations,product
from math import comb
import physical,block4,exacth14,shadow14types
HERE=Path(__file__).resolve().parent
prices=json.loads(zlib.decompress(base64.b64decode((HERE/'prices.b64').read_bytes())))
def cert(key,n,rows):
 y=prices[key];z=[0]*n;rv=0
 for i,t in y.items():
  assert type(t) is int and t
  row,b=rows[int(i)];rv+=b*t
  for k,a in row:z[k]+=a*t
 assert min(z)>=0 and rv<0,(key,rv,min(z))
 return n,len(rows),len(y),-rv,min(z)
def beta(s,n):q,r=divmod(s,n);return (n-r)*comb(q,2)+r*comb(q+1,2)
def cap(s,n):q,r=divmod(s,n);return (n-r)*beta(q,3)+r*beta(q+1,3)
def main():
 done=set()
 for m in(3,4):
  poss=[];open_=[];closed=[]
  for up,um in((0,0),(1,0),(1,1)):
   for j in range(5):
    a=m,up,um,j; key='.'.join(map(str,a))
    try:physical.mother(*a)
    except ValueError:continue
    poss.append((up,um,j))
    if key in prices:closed.append(cert(key,*physical.systems(*a)));done.add(key)
    else:open_.append((up,um,j))
  want3={(0,0,1),(0,0,2),(0,0,3),(1,0,1),(1,0,2),(1,1,1)}
  assert len(poss)=={3:15,4:12}[m] and set(open_)==(want3 if m==3 else {(0,0,2)})
  print('receipts',m,'arity-valid',len(poss),'strict',len(closed),'columns',sum(x[0] for x in closed),'min gap',min(x[3] for x in closed),'pre-shadow remaining',open_,flush=True)
 tab,allowed,totals=block4.stage(14)
 assert sum(tab.values())==642 and len(tab)==52 and len(allowed)==37 and totals=={(4,4,4,-32,96):1}
 assert (1,1,1,-8,24) in allowed and tuple(4*x for x in(1,1,1,-8,24)) in totals
 assert sum(1 for a,b in product(range(3),repeat=2)if a+b==1)==2
 # Exterior six -1's. b counts their number in the two all-negative near sites.
 assert [b for b in range(3)if 2-b<=0]==[2]
 k='4.0.0.2.1400';s=cert(k,*exacth14.systems(4,0,0,2,1400));done.add(k)
 assert s==(3168,4778,2465,82,80) and set(prices)==done
 print('a14 refined final: columns,rows,nonzero multipliers,gap,min column',s,flush=True)
 # a=12: four blocks of two H=1 positive vertices give a two-fold K4 cover.
 # Once every block has one near and one far, the near graph is a perfect matching.
 matchings=[{(0,1),(2,3)},{(0,2),(1,3)},{(0,3),(1,2)}]
 for M in matchings:
  E={tuple(sorted((2*i+a,2*j+(a^(int((i,j) not in M)))))) for i,j in combinations(range(4),2)for a in(0,1)}
  assert sum(all(edge in E for edge in combinations(v,2)) for v in combinations(range(8),4))==2
 # Fixed long line; sum_p beta(m_p,3), minimized by balanced root allocation.
 vals=[]
 for k in range(3):
  n=55+3*k;v=0
  while cap(v+1,n)<=19*10+6*142+2*128:v+=1
  vals.append(v)
 print('low-018 unfiltered per-long-line upper limits',vals,flush=True)
 print('PASS: no-026 all-rank common-root fixed-radius22 transverse-020 clique size <= 3',flush=True)
if __name__=='__main__':main()
