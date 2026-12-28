"""Exact verifier for the two-centre 230 obstruction. Python 3.8+, standard library.
No numerical optimizer is needed. The input is 30 sparse integer inequalities.
"""
import base64, itertools, json, zlib
from collections import Counter
from functools import reduce
from pathlib import Path

def check(ok,why):
    if not ok: raise ValueError(why)
def wt(n): return bin(n).count('1')
def mask(indices): return sum(1<<j for j in indices)
def matrix_catalogue():
    # Rows x,p,P0,P1,o+,c0,c1,c2; columns t,n,N0,N1,o-,m0,m1,m2.
    rows=[mask([0,2,3,5]), mask([1,5,6,7])]
    heads=(1,1,0,3,2,2)
    moulds=[tuple(b|mask(tail) for tail in itertools.combinations(range(2,8),4-wt(b))) for b in heads]
    all_boards=[]
    def scan(rows,col):
        if len(rows)==8:
            all_boards.append(tuple(rows)); return
        for new in moulds[len(rows)-2]:
            if any(wt(new&r)>2 for r in rows):continue
            nc=[old|(((new>>j)&1)<<len(rows)) for j,old in enumerate(col)]
            if any(wt(m)>4 or wt(m)+(7-len(rows))<4 for m in nc):continue
            if any(wt(c&d)>2 for c,d in itertools.combinations(nc,2)):continue
            scan(rows+[new],nc)
    scan(rows,[mask(i for i in (0,1) if rows[i]>>j&1) for j in range(8)])
    check(len(all_boards)==224,'single-parent shaper')
    reduced=set(); squ=0
    for a in all_boards:
        columns=[mask(i for i in range(8) if a[i]>>j&1) for j in range(8)]
        check(all(wt(a[0]&a[i])==wt(columns[0]&columns[i])==2 for i in (2,3)),'private common caps')
        if any(not a[2+i]>>(2+i)&1 for i in (0,1)):continue
        squ+=1
        # Only permute the two individually private c1,c2 and m1,m2.
        def canon(t):return t[:6]+tuple(sorted(t[6:]))
        flip=lambda r:(r&63)|((r&64)<<1)|((r&128)>>1)
        reduced.add(min(canon(a),canon(tuple(map(flip,a)))))
    check((squ,len(reduced))==(40,10),'canonical paired-square boards')
    return sorted(reduced)

NAMES=['x','t','y','z']+[f'{l}{i}{j}' for l in 'PN' for i in range(2) for j in range(2)]+[f'o{k}{i}' for k in 'fh' for i in range(2)]+[f'{k}{i}.{a}{b}' for k in 'fh' for i in range(2) for a in 'cm' for b in range(3)]
def shores(k,i):
    p,n=('y','z') if k=='f' else ('z','y')
    ij=lambda L,j:L+(str(i)+str(j) if k=='f' else str(j)+str(i))
    def ids(hero,base,L,h,o):
        return [NAMES.index(a) for a in [hero,base,ij(L,0),ij(L,1),f'o{k}{o}']+[f'{k}{i}.{h}{b}' for b in range(3)]]
    return ids('x',p,'P','c',i),ids('t',n,'N','m',1-i)
def pair(i,j):return (i,j) if i<j else (j,i)
def known_edges(H,masks):
    known={}
    def add(k,v):
        check(k not in known or known[k]==v,'contradictory fixed edge')
        known[k]=v
    fields=[]
    for s,(k,i) in enumerate(itertools.product('fh',range(2))):
        u,v=shores(k,i)
        fs={p:1 for p in u};fs.update({p:-1 for p in v});fields.append(fs)
        for side in (u,v):
            for a,b in itertools.combinations(side,2):add(pair(a,b),0)
        spectrum=[b for j,b in enumerate(H) if masks[s]>>j&1]
        check(len(spectrum)>0,'empty set of local boards')
        for r,a in enumerate(u):
            for t,b in enumerate(v):
                marks={q[r]>>t&1 for q in spectrum}
                if len(marks)==1:add(pair(a,b),marks.pop())
    for j in range(40,50):
        near={40:[2,3],41:[0,1]}.get(j,[0] if j<46 else [1])
        for i in range(4):add(pair(i,j),int(i in near))
    hood=[{j for j in range(50) if i!=j and known.get(pair(i,j))==1} for i in range(50)]
    check([len(n) for n in hood[:4]]==[14]*4,'incomplete hub neighborhoods')
    return known,fields,hood

def price(H,masks,cert):
    known,fields,hood=known_edges(H,masks)
    rows=[]
    def row(items,L,U):
        rows.append((items,L,U))
    for i in range(50):
        row([(pair(i,j),1) for j in range(50) if i!=j],0,14)
        for f in fields:row([(pair(i,j),c) for j,c in f.items() if i!=j],-4*f.get(i,0),-4*f.get(i,0))
    for i in range(50):
        for j in range(50):
            if i==j: continue
            row([(pair(i,h),1) for h in hood[j] if h!=i]+[(pair(i,j),1)],2 if j<4 else None,2)
    signed=[(r,1,h) for r,l,h in rows]+[(r,-1,-l) for r,l,h in rows if l is not None]
    co=Counter(); bound=0
    for idx,val in cert:
        check(type(val)==int and 0<val and 0<=idx<len(signed),'invalid price')
        r,sg,h=signed[idx];bound+=val*h
        for e,c in r:co[e]+=val*sg*c
    minimum=sum(c*known[e] if e in known else min(c,0) for e,c in co.items())
    check(minimum>bound,'failed exact Farkas inequality')
    return minimum-bound
def main(data):
    H=matrix_catalogue()
    cuts=json.loads(zlib.decompress(base64.b64decode(data)))
    allcases=set(itertools.product(range(10),repeat=4)); gaps=[]
    for masks,cert in cuts:
        check(len(masks)==4 and all(0<m<1024 for m in masks),'invalid domain')
        gaps.append(price(H,masks,cert))
        domain=itertools.product(*[[j for j in range(10) if m>>j&1] for m in masks])
        allcases.difference_update(domain)
    check(len(cuts)==30 and not allcases,'not all ordered canonical tuples excluded')
    print('PASS: 224 elementary boards; 40 with prescribed squares, 10 canonical. 30 exact prices cover all 10000 ordered tuples.')
    print('Strict integer certificate margins:', dict(sorted(Counter(gaps).items())))
if __name__=='__main__':
    main(Path(__file__).with_name('prices.b64').read_text().strip())
