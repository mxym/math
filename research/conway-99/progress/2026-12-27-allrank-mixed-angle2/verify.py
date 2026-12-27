#!/usr/bin/env python3
from collections import Counter
from itertools import combinations
# Every 016 has this signed C8-deck core, up to relabeling. Rows are one shore.
R=(53,77,83,106,154,166,169,212); n=16; ALL=(1<<16)-1
A=tuple(v<<8 for v in R)+tuple(sum(((v>>j)&1)<<i for i,v in enumerate(R)) for j in range(8))
def ids(m):
    while m:b=m&-m;yield b.bit_length()-1;m^=b
assert all(a.bit_count()==4 for a in A)
assert all(A[i]>>j&1==A[j]>>i&1 for i in range(16) for j in range(16))
nb=[0]*(ALL+1); ind=bytearray(ALL+1);ind[0]=1
for m in range(1,ALL+1):
    b=m&-m;i=b.bit_length()-1;r=m^b;nb[m]=nb[r]|A[i];ind[m]=int(ind[r] and not (A[i]&r))
def mass(m):return (m&255).bit_count()-(m>>8).bit_count()
I=[m for m in range(ALL+1) if ind[m] and m.bit_count()<=7]
def core_weights():
    out=[]
    for h,x in enumerate(I):
        for y in I[h:]:
            if x&y:continue
            f=x|y;s=mass(f);a=abs(mass(x)-mass(y));k=(f.bit_count()-a)//2
            if abs(s)>1 or a>6 or a==5 or (a>=3 and k):continue
            if any((A[i]&x).bit_count()>1 or (A[i]&y).bit_count()>1 for i in ids(ALL^f)):continue
            free=ALL&~(f|nb[f]);w=free
            while True:
                if ind[w] and mass(w)==3*s and all((A[i]&w).bit_count()<=3 for i in ids(ALL^(w|f))):
                    colors=tuple(0 if x>>i&1 else 1 if y>>i&1 else 2 if w>>i&1 else 3 for i in range(16))
                    out.append((x,y,w,a,k))
                if not w:break
                w=(w-1)&free
    return out
from itertools import permutations
from functools import cache
import json,base64,zlib,sys



def order(source,mask):
    v=next(iter(ids(mask)));h=[v]
    while len(h)<8:
        nxt=[j for j in ids(mask) if j not in h and (A[j]&A[h[-1]]).bit_count()==1]
        if not nxt:break
        h.append(min(nxt))
    assert len(h)==8
    return h
def autos():
    src=order(None,255);srcm=255
    for dstm in (255,65280):
        dst=order(None,dstm)
        for i in range(8):
            for u in (1,-1):
                p={v:dst[(i+u*k)%8] for k,v in enumerate(src)}
                b={sum(1<<p[v]for v in ids(A[k])):k for k in ids(ALL^srcm)}
                if set(b)!=set(A[k] for k in ids(ALL^dstm)):continue
                p.update({b[A[k]]:k for k in ids(ALL^dstm)})
                assert all({p[j]for j in ids(A[k])}==set(ids(A[p[k]])) for k in range(16))
                yield tuple(p[k]for k in range(16))
pe=list(autos());print('autos',len(pe),flush=True)
@cache
def masks(z):
    return tuple(sum(1<<p[i]for i in ids(z))for p in pe)
def can(x,y,w):
    return min((min(x1,y1),max(x1,y1),w1)for x1,y1,w1 in zip(masks(x),masks(y),masks(w)))
cols=Counter((can(x,y,w),a,k)for x,y,w,a,k in core_weights());print('canonical boards',len(cols),flush=True)
pa=list(combinations(range(16),2));deg=[(1<<i)|(1<<j)for i,j in pa];nn=[int(2-(A[i]>>j&1)-(A[i]&A[j]).bit_count())for i,j in pa]
g0=[(i,j)for i,j in combinations(range(8),2) if (A[i]&A[j]).bit_count()==1]
g1=[(i,j)for i,j in combinations(range(8,16),2)if (A[i]&A[j]).bit_count()==1]
hd=[0]+[(1<<i)|(1<<j)for i in range(8) for j in range(8,16)]
for p in g0:
 for m in g1:
    z=sum(1<<i for i in p+m)
    if all((A[i]&z).bit_count()<=1 for i in p+m):hd.append(z)
assert len(g0)==len(g1)==8
pop=(7,7,15,70);needed=[(0,4,0,10),(4,0,0,10),(0,0,0,14),(1,1,3,9)]
def matrix(b):
    x,y,w=b;r=ALL^(x|y|w);parts=[x,y,w,r]
    q=[next(j for j,s in enumerate(parts) if s>>i&1) for i in range(16)]
    rhs=list(nn)+[pop[i]-parts[i].bit_count() for i in range(4)]
    rhs += [needed[q[i]][k]-(A[i]&parts[k]).bit_count() for i in range(16)for k in range(4)]
    assert min(rhs)>=0
    hh=[]
    for m in hd:
        hit=[(m&s).bit_count()for s in parts];pr=[j for j,h in enumerate(deg)if m&h==h]
        for z in range(4):
            if any(v>u for v,u in zip(hit,needed[z])):continue
            rr=pr+[len(pa)+z]+[len(pa)+4+4*i+z for i in ids(m)]
            # Variables charging a zero target are themselves exactly zero.
            if any(rhs[i]==0 for i in rr):continue
            hh.append((m,z,tuple(rr)))
    return rhs,hh
if __name__=='__main__':
    from pathlib import Path
    src=Path(__file__).with_name('prices.b64').read_text()
    raw=json.loads(zlib.decompress(base64.b64decode(src)))
    cert={tuple(b):p for b,p in raw};assert len(cert)==len(raw)==59 and len(cols)==172
    stats=Counter();rawstat=Counter();strict=Counter();rows=[];seen=set()
    for (b,a,k),m in cols.items():
        rawstat[a,k]+=m
        if b not in cert:stats[a,k]+=m;continue
        seen.add(b);rhs,hh=matrix(b);pr=dict(cert[b]);assert len(pr)==len(cert[b])
        assert all(type(y)==int and 0<=j<len(rhs)for j,y in pr.items())
        v=sum(y*rhs[j] for j,y in pr.items());assert v<0
        assert all(sum(pr.get(i,0)for i in ar)>=0 for m,z,ar in hh)
        rows.append(v);strict[a,k]+=m
    assert seen==set(cert) and sum(rawstat.values())==2057
    expect={(1,0):496,(2,0):288,(1,1):224,(0,2):148,(0,1):80,(4,0):72,(3,0):64,(0,0):52,(6,0):8}
    assert stats==expect and rawstat[2,1]==16 and rawstat[2,2]==96
    print('PASS: all 2057 parent colorings, 172 named orbits, 59 strict integer separators.')
    print('product 2, 1 opposing overlap: 16 -> 0; 2 opposing overlaps: 96 -> 0')
    print('total remaining necessary colors:',sum(stats.values()),'max signed RHS:',max(rows),'counts:',sorted(stats.items()))
