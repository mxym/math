from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

def gram(X):
    return tuple(sum(((x>>i)&1)*((x>>j)&1) for x in X)&1 for i in range(10) for j in range(10))

for line in Path(sys.argv[1]).read_text().splitlines():
    words=line.split()
    fixed=int(words[words.index('fixed')+1])
    mixed=int(words[words.index('mixed')+1])
    ca=words.index('capacity')
    X=list(map(int,words[words.index('X')+1:ca]))
    direction,multiplicity=map(int,words[ca+1:ca+3])
    assert len(set(X))==36
    got=Counter(len({a>>8,b>>8,c>>8,d>>8}) for a,b,c,d in combinations(X,4) if a^b^c^d==0)
    assert (got[1]+got[2],got[4],got[3])==(fixed,mixed,0)
    wi=words.index('W')
    u,v=map(int,words[wi+1:wi+3])
    assert gram(X)==tuple(((u>>i)&1)*((v>>j)&1)^((v>>i)&1)*((u>>j)&1) for i in range(10) for j in range(10))
    pairs=[p for p in combinations(X,2) if p[0]^p[1]==direction]
    assert len(pairs)==multiplicity>=3
    print(words[1],fixed,mixed,direction,pairs)
assert len(Path(sys.argv[1]).read_text().splitlines())==16
print('ROOT_SIDON_R1_LITERAL_16_EXIT_0')
