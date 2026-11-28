#!/usr/bin/env python3
"""Exact independent finite fixtures on actual allowed graph paths."""
from fractions import Fraction as F
from collections import defaultdict
from math import lcm
from random import Random


def system(cols, rhs):
    rows = [list(row) for row in zip(*cols,rhs)]
    p = []
    for j in range(len(cols)):
        k = len(p)
        i = next((i for i in range(k,len(rows)) if rows[i][j]),None)
        if i is None:
            continue
        rows[i],rows[k] = rows[k],rows[i]
        rows[k] = [z/rows[k][j] for z in rows[k]]
        for i, row in enumerate(rows):
            if i != k and row[j]:
                rows[i] = [a-row[j]*b for a,b in zip(row,rows[k])]
        p.append(j)
    assert all(not row[-1] for row in rows[len(p):])
    return rows,p


def sol(C,y):
    a,p = system(C,y)
    z = [F(0)]*len(C)
    for i,j in enumerate(p):
        z[j] = a[i][-1]
    return z


def ker(C,d):
    a,p = system(C,[F(0)]*d)
    for j in range(len(C)):
        if j not in p:
            z = [F(0)]*len(C)
            z[j] = F(1)
            for i,k in enumerate(p):
                z[k] = -a[i][j]
            yield z


def act(C,z,d):
    return [sum((a*b for a,b in zip(row,z) if a and b), F(0)) for row in zip(*C)] if C else [F(0)]*d


def subtract(a,b):
    return [x-y for x,y in zip(a,b)]


def flower(words):
    E, count, v = [], 1, [F(1)]*2
    for word in words:
        start = 0
        for i, bit in enumerate(word):
            end = 0 if i==len(word)-1 else count
            count += end != 0
            E.append((start,end,[v] if bit=='1' else []))
            start = end
    return count,E


def test(U, edges, q, L, a, path, rng):
    n,d = len(path),len(U)
    starts = list(range(0,n,L))
    if n-starts[-1]<L:
        starts.pop()
    assert starts
    def blk(i):
        return min(i//L,len(starts)-1)
    def col(e,j,pow):
        return [x*u**pow for u,x in zip(U,edges[e][2][j])]
    coords = [(i,j,e,(e,j,(a+i)%q)) for i,e in enumerate(path) for j in range(len(edges[e][2]))]
    local = [[] for s in starts]
    for k,(i,j,e,t) in enumerate(coords):
        local[blk(i)].append(k)
    LC = [[col(coords[k][2],coords[k][1],a+coords[k][0]-s) for k in idx]
          for s,idx in zip(starts,local)]
    actual = [col(e,j,a+i) for i,j,e,t in coords]
    allmov = [[x*(u**q-1)*u**b for u,x in zip(U,packet)]
              for b in range(d*q+q) for _,_,packets in edges for packet in packets]
    # All observed types are included here because the given two positive models
    # have the same global moving span in every relevant lifted component.
    C = [allmov[j] for j in system(allmov,[F(0)]*d)[1]]
    phase_ids = defaultdict(list)
    for k, (i,j,e,t) in enumerate(coords):
        phase_ids[t].append(k)
    ncol = len(coords)
    out,count = [], [0,0,0,0]
    def new():
        return [F(0)]*ncol
    def add(buf,b,target,sgn):
        for k,z in zip(local[b],sol(LC[b],target)):
            buf[k] += sgn*z
    for b,Cb in enumerate(LC):
        for z in ker(Cb,d):
            buf = new()
            for k,x in zip(local[b],z):
                buf[k] = x
            out.append(buf)
            count[0] += 1
        if b+1<len(LC):
            for x in C:
                buf = new()
                add(buf,b,x,1)
                add(buf,b+1,[z/u**L for z,u in zip(x,U)],-1)
                out.append(buf)
                count[1] += 1
    def tel(buf,b,c,e,j,sgn):
        assert (c-b)%q==0
        for i in range(b,c,q):
            k = blk(i)
            b0 = a+i-starts[k]
            add(buf,k,subtract(col(e,j,b0+q),col(e,j,b0)),sgn)
    for (e,j,r),ids in phase_ids.items():
        for i,k in zip(ids,ids[1:]):
            buf = new()
            buf[k],buf[i] = F(1),F(-1)
            tel(buf,coords[i][0],coords[k][0],e,j,-1)
            out.append(buf)
            count[2] += 1
    th = sorted(phase_ids)
    virt = [(r-a)%q for e,j,r in th]
    virtcols = [col(e,j,a+t) for (e,j,r),t in zip(th,virt)]
    for z in ker(virtcols+C,d):
        b = z[:len(th)]
        buf = new()
        add(buf,0,act(virtcols,b,d),-1)
        for (e,j,r),t,b0 in zip(th,virt,b):
            k = phase_ids[e,j,r][0]
            buf[k] += b0
            tel(buf,t,coords[k][0],e,j,-b0)
        out.append(buf)
        count[3] += 1
    assert all(not any(act(actual,z,d)) for z in out)
    assert len(system(out,new())[1])+len(system(actual,[F(0)]*d)[1])==ncol
    if out:
        scale = lcm(*(x.denominator for b in out for x in b))
        M = [list(map(lambda x:int(scale*x), b)) for b in out]
        row = list(zip(*M))
        r = [F(rng.randrange(-11,12),rng.randrange(1,8)) for col in M]
        x = [sum(u*c for u,c in zip(v,r)) for v in row]
        y = [sum(u*round(c) for u,c in zip(v,r)) for v in row]
        assert act(actual,x,d)==act(actual,y,d)==[F(0)]*d
        assert all(abs(u-v) <= F(sum(map(abs,b)),2) for u,v,b in zip(x,y,row))
    return count


def main():
    rng = Random(142026)
    m,A = flower(['11','1100'])
    Q = F(1)
    B = [(0,0,[[Q,F(0),F(0)],[F(0),Q,F(0)]]),
         (0,0,[[Q,F(0),F(0)],[F(0),F(0),Q]])]
    counts, aggregate = 0, [0]*4
    for U,E,m,q,L in [([F(2),F(-2)],A,m,2,8),([F(2),Q,Q],B,1,1,4)]:
        for j in range(24):
            path, v = [], rng.randrange(m)
            for i in range(16+j//2):
                p,e = rng.choice([(p,e) for p,e in enumerate(E) if e[0]==v])
                path.append(p)
                v = e[1]
            s = test(U,E,q,L,j%q,path,rng)
            aggregate = [a+b for a,b in zip(aggregate,s)]
            counts += 1
    assert all(aggregate)
    print('{} actual paths and exact roundings; moves {} PASS'
          .format(counts,'/'.join(map(str,aggregate))))


if __name__=='__main__':
    main()
