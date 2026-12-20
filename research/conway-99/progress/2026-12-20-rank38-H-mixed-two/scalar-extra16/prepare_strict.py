"""Verify all bounded-integer observations and reproduce the forced list without floating point.
Usage: python prepare_strict.py pair-11.txt anchor-observations-016.tsv original-016.txt good-016.txt.
"""
from itertools import combinations
from collections import defaultdict
import sys
def read(path):
    data=iter(map(int,open(path).read().split()))
    def take(n):return [next(data)for _ in range(n)]
    out=[]
    for side in range(2):
        d=next(data);w=[take(18)for _ in range(d)];D=[take(18)for _ in range(18)];tr=[take(3)for _ in range(next(data))];G=[take(18)for _ in range(18)]
        out.append((d,w,D,tr,G))
    assert not list(data);return out
def main():
    from pathlib import Path
    chart=int(Path(sys.argv[2]).stem.split("-")[-1])
    left,right=read(sys.argv[1]);fp=open(sys.argv[2]);a,b,wi,wj,cell,cap,n0,n1=map(int,next(fp).split());obs=[list(map(int,l.split())) for l in fp]
    assert len(obs)==n0+n1 and [r[0]for r in obs]==[0]*n0+[1]*n1
    keep=[z for z in range(36)if z not in (0,6,12,18)]
    def metrics(u,v):
        if u<0:return 60 if v<0 else 10
        if v<0 or u==v:return 10
        if u//18!=v//18:return 2-int(u%18//6==v%18//6)
        return (left if u<18 else right)[2][u%18][v%18]
    sites=[-1]+keep;K=[[metrics(u,v) for v in sites] for u in sites]
    def certify(u):
        cost=u[0];q=u[1:];assert len(q)==33
        kq=[sum(a*b for a,b in zip(row,q))for row in K]
        assert sum(a*b for a,b in zip(q,kq))-14*kq[0]==392*cost
        assert kq[0]%14==0
        return q,kq,kq[0]//14
    tests=list(map(certify,obs))
    def tris(s,c):
        d,w,D,tr,G=s
        for i,v in enumerate(tr):
            sh=tuple(sum(x//6==h for x in v)for h in range(3))
            y=sum((c//7**k%7)*sum(w[k][x] for x in v)for k in range(d))%7
            yield (i,v,sh,y)
    candidates=[];g0=defaultdict(list)
    for j,y,sh,t in tris(right,b):g0[sh,t].append((j,y))
    km={s:i+1 for i,s in enumerate(keep)}
    for i,x,sh,t in tris(left,a):
        for j,y in g0[tuple(2-v for v in sh),-t%7]:
            c=list(x)+[z+18 for z in y];positions=[0]+[km[z]for z in c if z in km]
            candidates.append((i,j,c,positions))
    all0=(1<<len(candidates))-1;allowed=all0;ones=[];errs=[]
    for (cost,*_), (q,kq,n) in zip(obs,tests):
        p=[];e=[];ok=[]
        for _,_,_,positions in candidates:
            raw=sum(q[t]for t in positions);assert raw%14==0;v=raw//14
            p.append(v==1);e.append(v in(-1,2));ok.append(v*(v-1)//2<=cost)
        def bits(ll):
            out=bytearray((len(ll)+7)//8)
            for r,v in enumerate(ll):
                if v:out[r//8]|=1<<(r%8)
            return int.from_bytes(out,'little')
        allowed&=bits(ok);ones.append(bits(p));errs.append(bits(e))
    def arrays(i,j):
        pi,ki,ni=tests[i];pj,kj,nj=tests[j];val=sum(a*b for a,b in zip(pi,kj));assert val%196==0
        m=val//196;u,v=ones[i],ones[j]
        return [m,ni-m,nj-m,60-ni-nj+m],[u&v,u&~v,~u&v,~(u|v)]
    for i in range(n0):
        for j in range(i):
            nv,mv=arrays(i,j);assert min(nv)>=0
            for n,z in zip(nv,mv):
                if n==0:allowed&=~z
    if wj<0:assert cap==1;pick=errs[n0+wi]
    else:
        nv,mv=arrays(wi,wj);assert nv[cell]==cap;pick=mv[cell]
    # A retained word must be adjacent to exactly U/14 of the eight neighbors carrying each global Boolean observable.
    one=[14]+[0]*32
    T=sorted(set(min(tuple(q),tuple(v-w for v,w in zip(one,q)))for q,_,_ in tests[:n0]))
    invalid=[]
    for z,(_,_,w,Ps) in enumerate(candidates):
        if not (allowed>>z)&1:continue
        labels=[8]+[2-int(i in w)-sum((left if i<18 else right)[4][i%18][j%18] for j in w if j//18==i//18) for i in keep]
        if any((xx:=sum(x*y for x,y in zip(q,labels)))<0 or xx>112 or xx%14 for q in T):
            invalid.append(z);allowed &= ~(1<<z)
    print("outside per-neighbor true range",len(invalid),invalid[:20],flush=True)
    ids=[k for k in range(len(candidates))if allowed>>k&1];must=[k for k in ids if pick>>k&1]
    assert cap>0 and len(must)>=cap
    print('word count',len(candidates),'retained',len(ids),'forced count',cap,'domain',len(must))
    print('forced words:',[(k,candidates[k][0],candidates[k][1])for k in must])
    if len(sys.argv)>=4:
        original=[list(map(int,l.split())) for l in open(sys.argv[3])]
        original=[r for r in original if r[0] not in set(invalid)]
        open('anchor-%03d.txt'%chart,'w').write(''.join(' '.join(map(str,row))+'\n'for row in original))
        assert [(r[0],r[3],r[4])for r in original]==[(k,candidates[k][0],candidates[k][1])for k in must]
    if len(sys.argv)>=5:
        from pathlib import Path
        dest=Path(sys.argv[4])
        if dest.exists():assert ids==list(map(int,dest.read_text().split()))
        else:dest.write_text(''.join(str(k)+'\n'for k in ids))

    singles={}
    for i in range(n0):
        for j in range(i):
            nv,mv=arrays(i,j)
            for n,z in zip(nv,mv):
                if n==1: singles[z&allowed]=None
    for j in range(n0,len(tests)):singles[errs[j]&allowed]=None
    with open('clique-%03d.txt'%chart,'w')as fp:
        for ms in singles:
            if ms.bit_count()<2:continue
            data=[];z=ms
            while z: bit=z&-z;data.append(bit.bit_length()-1);z^=bit
            print(len(data),*data,file=fp)
    one=[14]+[0]*32;T=sorted(set(min(tuple(q),tuple(v-w for v,w in zip(one,q)))for q,_,_ in tests[:n0]))
    KQ=[[sum(x*y for x,y in zip(row,q)) for row in K]for q in T]
    G=[[sum(x*y for x,y in zip(u,kv))for kv in KQ]for u in T];assert all(x%196==0 for row in G for x in row)
    G=[[x//196 for x in row]for row in G];N=[G[j][j]for j in range(len(T))]
    with open('cadj-%03d.txt'%chart,'w')as o,open('cadj-mask-%03d.txt'%chart,'w')as mask:
        print(len(T),len(ids),file=o);print(*N,file=o)
        for row in G:print(*row,file=o)
        for z in ids:
            _,_,w,Ps=candidates[z]
            # Every contact i and the far word r have 2-1[r~i] mutual neighbors.
            # Subtract all already visible common neighbors in the old wing.
            labels=[8]+[2-int(i in w)-sum((left if i<18 else right)[4][i%18][j%18]for j in w if j//18==i//18)for i in keep]
            V=[sum(q[k]for k in Ps) for q in T];U=[sum(x*y for x,y in zip(q,labels))for q in T]
            assert all(v in (0,14) for v in V)and all(0<=u<=112 and u%14==0 for u in U)
            print(z,*[v//14 for v in V],*[u//14 for u in U],file=o);print(z,sum(1<<i for i in w),file=mask)
    print('additional boolean pair tables',len(T),'sites',len(ids),'unit cells',sum(z.bit_count()>1 for z in singles))
if __name__=='__main__':main()
