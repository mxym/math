"""Rank-38 entrance 018 present,026 absent. The 337 field is forced."""
from collections import Counter
from itertools import product
names='dlkgaucvw'
clauses=('ak','cu','lw','dgu','gku','glu','guw','kuw','acdg','acgl','adgw')
before=Counter();after=Counter();drop=[];masks=[]
for t in product((0,1),repeat=9):
 P={s for s,b in zip(names,t) if b}
 if any(not P.intersection(cl) for cl in clauses):continue
 if P.issubset('lau') or P.issubset('auvw') or not P.intersection('gacvw'):continue
 if 'd' in P and 'u' not in P:continue
 if 'u' not in P and not set('agkc')<=P:continue
 if not P.intersection('dgkwc'):continue
 before[2+len(P)]+=1
 if not P.intersection('gacw'):drop.append(''.join(k for k in names if k in P));continue
 masks.append(P);after[2+len(P)]+=1
assert sum(before.values())==135 and sum(after.values())==134 and drop==['dlkuv']
assert dict(sorted(after.items()))=={6:12,7:39,8:47,9:27,10:8,11:1}
print('At most',sum(after.values()),'formal assignments remain:',sorted(after.items()),'; newly excluded',drop)

# All bounds are on the same integer N: one per true unoriented 018 axis.
# These general rows are prerequisites from published marker-channels and no127 inventory.
lower={'l':681,'lk':1117,'dk':250,'g':209,'u':2561}
lower.update({ k.split('_')[0]:v for k,v in {'d_n': 46, 'kw_n': 38, 'a_n': 646, 'c_n': 867, 'dg_n': 457, 'kgw_n': 258, 'kc_n': 1620, 'ac_n': 1360, 'dlkgv_n': 1477, 'dlgav_n': 1622, 'dlgcv_n': 1627, 'cgw_n': 1426}.items() })
required=lambda P:max([0]+[v for m,v in lower.items() if not P.intersection(m)])
assert min(required(P)for P in masks if len(P)==4)==457
assert min(required(P)for P in masks if len(P)==5)==250
assert min(required(P)for P in masks if len(P)==6)==38
for N,least in ((37,9),(249,8),(456,7),(1359,6)):
 remain=[P for P in masks if required(P)<=N]
 assert min(2+len(P)for P in remain)==least
 print('N <=',N,'at most',len(remain),'formal supports; by size',sorted(Counter(2+len(P)for P in remain).items()))
assert [P for P in masks if len(P)==4 and required(P)<1360]==[set('lauc')]
assert [P for P in masks if len(P)==6 and required(P)<=37]==[]
assert set(tuple(sorted(P))for P in masks if len(P)==5 and required(P)<457)==set(tuple(sorted(set(names)-set(s)))for s in ('dkvw','kgvw'))
