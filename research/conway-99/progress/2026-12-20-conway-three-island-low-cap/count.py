"""Filter the finite catalogue. All indices refer to the SOURCE label, not its array position in a subset."""
import sys
from itertools import permutations
from collections import Counter

def ints(fields):
    return tuple(map(int,fields))
with open(sys.argv[1]) as f:
    rows=[ints(l.split()) for l in f]
with open(sys.argv[2]) as f:
    nodz={ints(l.split()[1:]) for l in f if l.startswith('NO ')}
with open(sys.argv[3]) as f:
    nogr={r[:2]+(3,)+r[2:] for l in f if l.startswith('ZERO ') for r in [ints(l.split()[1:])]}
assert len(rows)==len(set(rows))==12041 and (nodz|nogr)<=set(rows) and not nodz&nogr
perm=list(permutations(range(7)))
lo=(0,1,0,1,1,1,2) # respective counts in 14,15,23,26,35,46,56
ct=Counter()
for row in rows:
    p,q,e,*dm=row
    k=max(lo[i]+lo[perm[p][i]]+lo[perm[q][i]] for i in range(7))
    for stage,blocked in [('all',set()),('dz',nodz),('group',nodz|nogr)]:
        if row not in blocked:
            ct[stage,e,0]+=1
            ct[stage,e,1]+=(k<=4)
for stage in ['all','dz','group']:
    before=[ct[stage,e,0] for e in range(4)]
    after=[ct[stage,e,1] for e in range(4)]
    print(stage, 'before',before,'with low bound',after)
assert [ct['group',e,1] for e in range(4)]==[2850,4921,2180,31]
