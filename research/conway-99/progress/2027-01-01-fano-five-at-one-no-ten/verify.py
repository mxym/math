"""Complete test for five pairwise two-contact Fano axes through a vertex."""
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
from subprocess import run, PIPE
from tempfile import TemporaryDirectory
import json, sys
if not __debug__:raise RuntimeError("Enable assertions")

F=range(5)
edges=list(combinations(F,2))
labels=[frozenset(p) for p in edges]+[frozenset()]*4
def pair(x,y):
    return (x,y) if x<y else (y,x)
def generate(v,matching=()):
    if not v:
        cross={pair(i,j) for a,b in matching for i in labels[a] for j in labels[b]}
        if len(cross)==10:yield matching
        return
    a,*r=v
    for b in r:
        if not (labels[a]&labels[b]):
            yield from generate([j for j in r if j!=b],matching+((a,b),))
perms=list(permutations(F))
codes=[[sum(1<<p[j] for j in s)for s in labels]for p in perms]
def matching_key(m):
    return min(tuple(sorted(pair(v[i],v[j])for i,j in m)) for v in codes)
def signed(m):
    tips=[v for e in m for v in e]
    masks=[sum(1<<j for j,v in enumerate(tips)if v>>i&1)for i in F]
    pos={e for b in masks for e in combinations([t for t in range(14) if b>>t&1],2)}
    neg=[]
    for b in masks:
        u=[2*i for i in range(7) if not (b>>(2*i)&3)]
        assert len(u)==3
        options=[]
        for a,c,d in product((0,1),repeat=3):
            x,y,z=[v+h for v,h in zip(u,(a,c,d))]
            row=((x,y),(x^1,z),(y^1,z^1))
            if not pos.intersection(row):options.append(row)
        neg.append(options)
    for rows in product(*neg):
        if len(set().union(*rows))!=15:continue
        yield [[(2*i,2*i+1)for i in range(7)],masks,rows]

def full_key(board):
    pairs,masks,rows=board
    labels=[tuple(i for i,b in enumerate(masks)if b>>j&1)for j in range(14)]
    unused=[j for j,l in enumerate(labels)if not l]
    assert len(unused)==4 and sorted(filter(None,labels))==edges
    best=None
    for p in perms:
        target=[edges.index(pair(p[l[0]],p[l[1]])) if l else 0 for l in labels]
        for y in permutations(range(10,14)):
            for i,j in zip(unused,y):target[i]=j
            def relabel(ls):
                return tuple(sorted(pair(target[i],target[j]) for i,j in ls))
            m=relabel(pairs)
            if best is not None and m>best[0]:continue
            k=(m,tuple(relabel(rows[p.index(i)]) for i in F))
            if best is None or k<best:best=k
    return best
def inputs():
    raw=list(generate(list(range(14))))
    mk=sorted(set(map(matching_key,raw)))
    boards=[b for m in mk for b in signed(m)]
    uniq={full_key(b):b for b in boards}
    print('labelled, representatives, signed, signed orbits:',len(raw),len(mk),len(boards),len(uniq),flush=True)
    assert (len(raw),len(mk),len(boards),len(uniq))==(1578,4,144,20)
    return ''.join(json.dumps([0,0,0,i,*b])+'\n' for i,b in enumerate(uniq.values()))

def main():
    src=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-31-fano-seven-light-sixteen'
    source=(src/'joint.cpp').read_bytes()
    assert sha256(source).hexdigest()=='faf76a2215711a1ea1181b404febfe7a293c0571dd5163ff5b2e4bf01a91c301'
    a=source.decode().replace('i<7;i++)','i<5;i++)').replace('j<7;j++)','j<5;j++)')
    a=a.replace('k!=67','k!=53').replace('at=4;for(int i=0;i<5;i++)','at=4;for(int i=0;i<7;i++)')
    assert 'k!=53' in a and 'at=4;for(int i=0;i<7;i++)' in a
    rows=inputs()
    with TemporaryDirectory() as wd:
        path=Path(wd)
        (path/'test.cpp').write_text(a)
        run(['g++','-O3','-std=c++17','test.cpp','-o','run'],cwd=path,check=True)
        ans=run(['./run','5000000','50000','10000'],input=rows,cwd=path,stdout=PIPE,stderr=PIPE,text=True,check=True)
        print(ans.stderr.strip())
        assert ans.stderr.startswith('FINAL 20 0 ') and 'limits 0 incom 0' in ans.stderr
        assert not ans.stdout
    print('PASS: at most four pairwise two-contact axes through a common site.')
if __name__=='__main__':main()

