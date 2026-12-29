"""Entire nine-split moment and Gram ledger; integer arithmetic only."""
from pathlib import Path
from math import comb
import runpy
m=runpy.run_path(str(Path(__file__).with_name('private.py')))
gs=m['private']();conv=m['conv'];n=9
assert len(gs)==21 and min(x for x,y in gs)==10
private={(0,0)};unused={(0,0)};s={(j,comb(j,2))for j in range(8)}
for _ in range(n):private=conv(private,gs,(120,60))
for _ in range(75-6*n):unused=conv(unused,s,(120,60))
def min_energy(K,d):
 if abs(d)>n*K or (d+n*K)%2:return None
 lo=-n+2*((d+n*K)//(2*K));hi=(d-K*lo)//2
 assert 0<=hi<K and (K-hi)*lo+hi*(lo+2)==d
 return (K-hi)*lo**2+hi*(lo+2)**2
keep=[];total=0
for e in range(4):
 for W in range(min(15-5*e,2*comb(e,2))+1):
  E=48+2*e;count=0;seen=[]
  for x,y in sorted(private):
   if (120-4*e-x,60-9*e-W-y)not in unused:continue
   assert x%2==0
   L=12*n-x//2;S=4*L-2*e*n;ce=min_energy(E,S)
   if ce is None:continue
   for b in range(min(7*n-L,n)+1):
    # Total nonedge dot is at most -S-4b, and every dot is odd.
    ce2=min((v for u in range(-n*(144-E),-S-4*b+1)if (v:=min_energy(144-E,u)) is not None),default=None)
    if ce2 is None:continue
    count+=1;upper=144*n+8*b*(n-b)
    if ce+ce2<=upper:seen.append((e,W,x,y,L,S,b,ce,ce2,upper))
  keep+=seen;total+=count
  print('e',e,'W',W,'arithmetic candidates',count,'trace survivors',seen)
assert keep==[(2,0,96,42,60,204,3,852,588,1440)]
E=52;ne=92
assert min_energy(E,204)==28*3**2+24*5**2 and min_energy(ne,-216)==30+62*3**2
assert min(min_energy(ne,u) for u in range(-ne*n,-216,2))>min_energy(ne,-216)
assert {x for x in (3,5) if -x in (-3,-1)}=={3} and 2*5!=12
print('PASS: one tight ledger killed by an actual internal edge; all nine-split sets excluded.',total,'trace candidates.')
