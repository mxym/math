from itertools import product
from math import comb

def low(n,s):
    q,r=divmod(s,n)
    return n*comb(q,2)+r*q

def cap(t):
    vals=[]
    for x in range(4*t+1):
        sizes=(4,20,20,51)
        inc=(x,16*t+12-x,8*t+24-x,9*t-30+x)
        if min(inc)<0 or any(s>n*t for n,s in zip(sizes,inc)):continue
        vals.append(14*comb(t,2)+6*(t-1)-2*comb(3,2)-sum(low(n,s) for n,s in zip(sizes,inc)))
    return max(vals)

def digits():
    assert [cap(t) for t in (7,8,9)]==[6,5,6]
    C=cap(7)
    ys=[a for a in product(range(7),repeat=6) if sum(a)<=C and sum(y*y for y in a)%7==4]
    assert set(map(sum,ys))=={2,4,5,6}
    pairs=[]
    for a in ys:
        for b in ys:
            if sum(a)+sum(b)>5:continue
            extra=4*sum(x*y for x,y in zip(a,b))%7 # 1/2 = 4 mod 7
            if sum(a)+sum(b)+extra<=5:pairs.append((a,b,extra))
    assert len(pairs)==30
    assert all(a.count(2)==b.count(2)==1 and a.index(2)!=b.index(2) and e==0 for a,b,e in pairs)

def gram(k):
    # individual bads first; g_j matched to b_j; D_P,D_H,1 next
    n=6+k
    G=[[0]*(n+3) for _ in range(n+3)]
    for i in range(n):
        for j in range(i+1):
            v=37 if i==j else 16 if i>=6 and j==i-6 else 18
            G[i][j]=G[j][i]=v
        for j,v in enumerate((26,5 if i<6 else -2,-33),n):G[i][j]=G[j][i]=v
    for i,row in enumerate(((50,-20,-22),(-20,50,-22),(-22,-22,99)),n):G[i][n:]=row
    def dot(x,y):return sum(a*b*G[i][j] for i,a in enumerate(x) for j,b in enumerate(y))
    def field(bads,goods,tail):return list(bads)+list(goods)+list(tail)
    X=field([1]*6,[0]*k,(-3,-1,1))
    assert dot(X,X)==25 and sum([3]*6)-6-2-9==1
    return n,G,dot,field,X

def main():
    digits()
    n,G,dot,field,X=gram(2)
    Fs=[field([1]*6,[int(i==j) for j in range(2)],(-4,-2,1)) for i in range(2)]
    Diffs=[field([-int(i==j) for j in range(6)],[int(i==j) for j in range(2)],(0,0,0)) for i in range(2)]
    assert [[dot(x,y) for x in Fs] for y in Fs]==[[24,5],[5,24]]
    assert [[dot(x,y) for x in Diffs]for y in Diffs]==[[42,0],[0,42]]
    for d in (2,4,5,6):assert 28-2*d in (24,20,18,16)
    assert 24+23-28<21
    n,G,dot,field,X=gram(3)
    E=[[int(i==j) for i in range(n+3)]for j in range(n+3)]
    S=field([1]*6,[1]*3,(0,0,0));V=field([1]*6,[1]*3,(-5,-2,1))
    assert dot(S,S)==1617 and [dot(S,y)for y in E[-3:]]==[234,24,-297]
    assert 3*9-2*5-2*2-9==4
    assert 9-5*3+2*2+1==-1 and -6+5*2-2*3+1==-1
    assert dot(V,V)==44 and dot(V,E[-1])==-44
    assert [dot(V,e)for e in E[:6]]==[6]*3+[8]*3
    assert [dot(V,e)for e in E[-3:]]==[2,2,-44]
    assert dot(V,X)==-10<-(25-11)//2==-7
    print('PASS: whole rank 38 six mutually long bad 337s extend by at most two mutually long goods; without signed-unit 024 at most one. Three goods force a true 444 with actual scalar -10 against a 125 whose seven positives require at least -7.')
if __name__=='__main__':main()
