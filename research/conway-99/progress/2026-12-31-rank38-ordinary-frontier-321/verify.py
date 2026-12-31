"""Discrete rank-38 frontier; Python integers only."""
if not __debug__:
    raise RuntimeError("assertions required")

def limits(n,t,f):
    p=f*(f-1)//2
    lower=max(0,p-(2399*t+18600*f+30223*n-1380562)//292)
    edge=(65745*t-12296*f*f+352251*f)//40302
    r=14*f%8
    occupancy=(972*f-20*f*f+36*t-9*r*(8-r))//72
    tau=sum(i//10 for i in range(f))
    if t<tau:return 1,0
    proj=(f*(36-f)+9*t+18*min(t//2,t-tau))//18
    return lower,min(p,edge,occupancy,proj)

def possible(n,t):
    return [f for f in range(55) if (lambda l,h:l<=h)(*limits(n,t,f))]

def main():
    for x in range(9):
        for y in range(9):
            z=(x+y)%8
            assert x*(8-x)+y*(8-y)>=z*(8-z)
    frontier=[321,309,297,285,273,261,250,239,229,218,208,197,187,176,166,155,145,134,124,114,104,95,85,76,66,57,48,41,36,30,26,22,18,15,12,9,7,5,4,2,0]
    for n,t in enumerate(frontier):
        assert possible(n,t)
        assert t==0 or not possible(n,t-1)
        assert t+11*n>=316 and t+12*n>=321
    assert 11*len(frontier)>316 and 12*len(frontier)>321
    print("PASS lower bounds for N=0..40:",frontier)
    for n in [0,1,2,5,6,7,39,40]:
        print(n,frontier[n],possible(n,frontier[n]))
    print("PASS T + 12N >= 321 and T + 11N >= 316; T=0 requires N >= 40.")
if __name__=='__main__':
    main()
