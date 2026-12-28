from itertools import permutations
pp=list(permutations(range(3)))
def make(u,v,w0,w1):
    N=[[0]*39 for _ in range(39)];edge=lambda i,j:(N[i].__setitem__(j,1),N[j].__setitem__(i,1))
    edge(0,1);edge(0,2);edge(1,2)
    for ax in (0,6):
        for x in range(3):
            for y in range(3):
                if x!=y:edge(27+ax+x,27+ax+3+y)
    for s,(t,win) in enumerate(((u,3),(v,15))):
        cs=[i for i in range(36)if t>>i&1];assert len(cs)==12
        for j,(i,k)in enumerate(map(lambda h:divmod(h,6),cs)):
            edge(s,win+j);edge(win+j,27+i);edge(win+j,33+k)
    def ids(mask,w,c):
        return [w+i for i,h in enumerate(h for h in range(36)if mask>>h&1)if (h//18)*2+(h%6)//3==c]
    for c,w in enumerate((w0,w1)):
        a=[w//216,w//36%6,w//6%6,w%6]
        U=[ids(u,3,e)for e in (c,3-c)];V=[ids(v,15,e)for e in (c,3-c)]
        for pair,pm in zip([(U[0],U[1]),(V[0],V[1]),(U[0],V[1]),(U[1],V[0])],a):
            for i in range(3):edge(pair[0][i],pair[1][pp[pm][i]])
    return [sum(v<<i for i,v in enumerate(t))for t in N]
