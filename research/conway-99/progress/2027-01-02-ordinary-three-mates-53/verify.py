"""Exact integer separation of every one-outside-tip row; no graph cache or solver."""
from itertools import combinations, product
from collections import Counter
if not __debug__:raise RuntimeError('do not disable assertions')

def rows():
    groups=((0,1),(2,3),(4,5))
    triangles=list(product(*groups))
    pairs=[(x,y)for a,b in combinations(groups,2)for x in a for y in b]
    names=0
    roles=set()
    for s in range(256):
        A=[t for i,t in enumerate(triangles) if s>>i&1]
        used={pair for t in A for pair in combinations(t,2)}
        if len(used)!=3*len(A):continue
        other=[pair for pair in pairs if pair not in used]
        for t in range(1<<len(other)):
            B=[pair for j,pair in enumerate(other) if t>>j&1]
            a,b=len(A),len(B)
            if not a+b:continue
            d=Counter(x for q in A+B for x in q)
            if any(min(d[x]for x in q)>1 for q in A):continue
            names+=1
            take=sum(min(d[x]for x in q)==1 for q in B)
            maxB=max(Counter(x for edge in B for x in edge).values(),default=0)
            for i in range(take+1):
                for e in range(b-i+1):
                    for f in range((b-e+2)//3,b-e+1):
                        # Exterior degree e+f; repeat counts on a fixed exterior edge form a matching.
                        if e+f<maxB or b-e>f*(len(d)//2):continue
                        roles.add((a,b,e+2*i,e+f,2*(len(d)-a-i)+f))
    return names,roles
def main():
    n,allrows=rows();print('named central selections',n,'grouped',len(allrows))
    for o in (7,8):
        R=[(a,b,c,d,w) for a,b,c,d,w in allrows if d<=6]
        if o==7:
            margins=[87*w-106*a-99*b+21*c+24*(d==6)-204 for a,b,c,d,w in R]
            right=106*8+99*30-21*30-24+204*7
            den=87
        else:
            margins=[9*w-11*a-10*b+2*c-21 for a,b,c,d,w in R]
            right=11*8+10*30-2*30+21*8
            den=9
        assert min(margins)>=0 and right>52*den
        print('outside',o,'rows',len(R),'minimum margin',min(margins),'summed',right,'>',52*den)
    print('PASS: three physical mate classes have combined load <=53.')
if __name__=='__main__':main()
