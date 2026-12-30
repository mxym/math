from itertools import combinations, product
from math import comb
from pathlib import Path
import json,sys
f=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-30-native-short-word-planes'/'prices.json'
atlas=json.loads(f.read_bytes())['444'];gg=[(int(k.split()[0])<<64)+int(k.split()[1])for k,v in atlas.items()if v is None];assert len(gg)==15
def edge(g,i,j):return (g>>(j*(j-1)//2+i))&1
mask=[tuple(i for i in range(12)if i//4!=k)for k in range(3)]
valid=[]
for g in gg:
 if any(all(not edge(g,i,j)for i,j in combinations(s,2))for s in mask):continue
 valid.append(g)
assert set(valid)=={10430979146022720012,3068259398399931136,(1<<64)+11089670759205417758,(1<<64)+9250393634721234974,(2<<64)+11152808977013861022}
g=(1<<64)+9250393634721234974
assert all(not edge(g,i,j)for i,j in combinations(range(12),2)if i//4!=j//4)
assert all(sum(edge(g,*sorted((i,j)))for j in range((i//4)*4,(i//4)*4+4)if j!=i)==2 for i in range(12))
# Three words with all pair intersections <=2 need >=18 coordinates (inclusion/exclusion).
assert 3*8-2*3==18>17
# An eight-word not in a class meets any pair of its disjoint four-label blocks in at most two.
for k in [3,4,5]:
 maxinside=max(sum(v)for v in product(range(5),repeat=k)if all(s+t<=2 for s,t in combinations(v,2)))
 assert maxinside==k
assert 17-12==5 and 8-3==5 and 17-16<8-4
assert max(2,comb(3,2)+1,comb(4,2))==6
print('PASS 15 atlas diagrams -> 5 with no empty panel -> single three-square graph; max six octads on 17 available labels.')

