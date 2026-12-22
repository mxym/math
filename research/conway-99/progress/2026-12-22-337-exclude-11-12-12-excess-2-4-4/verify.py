"""Exact pair-capacity obstruction for the (11,2)+(12,4)+(12,4) branch.
Standard Python 3 only. No numerical solver, stochastic search or input data.
"""
from itertools import combinations
from collections import Counter
def core(m,n):
    # The first component consists of two hats and four internally disjoint
    # paths of edge-lengths 3,3,3,4, giving global sites 0,...,10.
    edges=[]; nxt=2
    for ell in (3,3,3,4):
        chain=[0,*range(nxt,nxt+ell-1),1]; nxt+=ell-1
        edges.extend(zip(chain,chain[1:]))
    assert nxt==11
    p={0,1}; q={0,1}
    for base,mask in ((11,m),(23,n)):
        for i in range(8):
            edges.extend([(base+i,base+(i+1)%8),(base+i,base+8+i%4)])
            (p if mask & (1<<i) else q).add(base+i)
    adj=[set() for _ in range(35)]
    for x,y in edges:
        adj[x].add(y);adj[y].add(x)
    return p,q,adj
def orbit(mask):
    return {sum(1<<((k+d*i)%8) for i in range(8) if (mask>>i)&1)
            for k in range(8) for d in (-1,1)}
def rootcases():
    balanced=[m for m in range(256) if m.bit_count()==4 and
      all(len({(m>>((i+k)%8))&1 for k in range(3)})==2 for i in range(8))]
    representatives=sorted({min(orbit(m)) for m in balanced})
    assert representatives==[43,45,51,85]
    assert all((255-m) in orbit(m) for m in representatives)
    def edgecount(m):return sum((m>>i)&(m>>((i+1)%8))&1 for i in range(8))
    return [(a,b) for i,a in enumerate(representatives) for b in representatives[i:]
            if edgecount(a)+edgecount(b)==3]
def prove(m,n,rootname,cert):
    p,q,adj=core(m,n)
    if rootname=="q":p,q=q,p
    # k_x = number of the four near-p zero sites that touch negative x,
    # obtained by subtracting the shared old negative neighbors of p,x.
    k=[2-int(x in p)-len(adj[x]&p) for x in range(35)]
    assert min(k)>=0 and sum(k)==28
    w=[cert.get(x,0) for x in range(35)]
    target=sum(a*b for a,b in zip(k,w));assert target<0
    elig=[x for x in range(35) if k[x]]
    def mask(els):return sum(1<<x for x in els)
    P,Q=mask(p),mask(q); ne=[mask(a) for a in adj]
    conflicts=[]
    for x,y in combinations(elig,2):
        left=2-int(y in adj[x])-len(adj[x]&adj[y])-int(x in p and y in p)-int(x in q and y in q)
        assert left>=0
        if left==0:conflicts.append((1<<x)|(1<<y))
    minvalue=10000;cnt=0;hits=Counter()
    for members in combinations(elig,7):
        S=mask(members)
        if (S&P).bit_count()!=1 or (S&Q).bit_count()>2:continue
        if any(S&b==b for b in conflicts):continue
        if any((S&ar).bit_count()+int(x in p)>2-((S>>x)&1) for x,ar in enumerate(ne)):continue
        h=sum(w[x] for x in members)
        minvalue=min(minvalue,h);cnt+=1;hits[h]+=1
    assert cnt>0 and minvalue>=0
    print((m,n),rootname,"columns",cnt,"margin",target,"minimum",minvalue)
def main():
    assert rootcases()==[(43,51),(45,51)]
    # raw LP row 3+i is near-p; 38+i is near-q. Site numbers below are global.
    c1={i:-4 for i in (0,2,4,6,8)};c1.update({9:1,14:2,16:2,19:1,21:1,22:1,33:1,34:1})
    c2={i:-4 for i in (2,3,4,5,6,7,8,10)};c2.update({9:1,12:6,15:6,19:1,20:1,21:1,22:1,31:1,32:1})
    prove(43,51,"p",c1)
    prove(45,51,"q",c2)
if __name__=='__main__':main()
