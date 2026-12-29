"""No atlas or solver. Enumerate connected seven-vertex subgraphs of girth >=6 by pruning."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
def run():
    mx=[]
    for n in range(8):
        edges=list(combinations(range(n),2));adj=[0]*n;best=0
        def dfs(i,count):
            nonlocal best
            if count+len(edges)-i<=best:return
            if i==len(edges):best=count;return
            a,b=edges[i]; seen=1<<a
            for _ in range(4):
                new=seen
                for z in range(n):
                    if seen>>z&1:new|=adj[z]
                seen=new
            if not seen>>b&1: # adding edge may not create C3, C4, C5
                adj[a]^=1<<b;adj[b]^=1<<a
                dfs(i+1,count+1);adj[a]^=1<<b;adj[b]^=1<<a
            dfs(i+1,count)
        dfs(0,0);mx.append(best)
    assert mx==[0,0,1,2,3,4,6,7]
    def den(k,e):
        return Q(1,k)+Q(k-1,k)*Q(100,784)+Q(2*e,k*k)*Q(189,784)-Q(1,44)
    u=Q(9*2970,22); B=den(7,0)
    for v,e in enumerate(mx):
        rho=(u-162)/(u-162*(7-v)/Q(7))
        assert rho*rho*den(7,e)<=B<Q(7,30)
    assert all((Q(9*p-11,196))in [Q(-17,28),Q(-2,7),Q(1,28),Q(5,14)]for p in [-12,-5,2,9])
    print('girth>=6 induced-graph edge maxima n=0..7:',mx,'seven-field coefficient',B,'PASS')
    return B
if __name__=='__main__':run()
