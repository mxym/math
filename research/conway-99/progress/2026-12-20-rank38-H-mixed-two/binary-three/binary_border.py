from anchor_verify import read
from itertools import combinations
from collections import Counter
def main():
    L,R=read('pair-11.txt');A=[[0]*39 for _ in range(39)]
    for i in range(3):
        for j in range(3):A[i][j]=int(i!=j)
    for s,(_,W,D,T,G)in enumerate((L,R)):
        z=3+18*s
        for i in range(18):
            A[i//6][z+i]=A[z+i][i//6]=1;A[z+i][z:z+18]=G[i]
    Q=[[27*(i==j)-9*A[i][j]+1 for j in range(39)]for i in range(39)];qv=lambda v:sum(Q[i][j]for i in range(39)for j in range(39)if v>>i&v>>j&1)//2%2
    def pair(v,w):return sum(Q[i][j]for i in range(39)for j in range(39)if(v>>i)&(w>>j)&1)%2
    U=[1<<i for i in range(39)]; arf=0
    while True:
        gr=next(((u,v)for i,u in enumerate(U)for v in U[i+1:] if pair(u,v)),None)
        if gr is None:break
        u,v=gr;arf^=qv(u)*qv(v);U=[w^(u if pair(w,v)else 0)^(v if pair(w,u)else 0)for w in U if w!=u and w!=v]
    # A neighbor mask gives one test for each radical element. Eliminate four intrinsic relations using
    # each shore's two and the H component's three contacts (right total three follows).
    rail=[]
    for *_,T,G in (L,R):
        sets={}
        for tr in T:
            sh=tuple(sum(z//6==h for z in tr)for h in range(3));sets.setdefault(sh,[]).append(sum(1<<z for z in tr))
        rail.append(sets)
    X=[1|((u|(v<<18))<<1)for sh,S in rail[0].items()for u in S for v in rail[1][tuple(2-i for i in sh)]]
    thin=[];basis={}
    for u in U:
        coef=(u.bit_count()%2)|((u>>3)<<1);
        bits=bytearray((len(X)+7)//8)
        for i,x in enumerate(X):
            if (coef&x).bit_count()&1:bits[i//8]|=1<<(i%8)
        val=int.from_bytes(bits,'little')
        while val and val.bit_length()in basis:val^=basis[val.bit_length()]
        if val:basis[val.bit_length()]=val;thin.append(coef)
    assert len(thin)==7 and arf==1 and len(U)==11 and not any(map(qv,U))
    def K(i,j):
        if i==0:return 60 if j==0 else 10
        if j==0 or i==j:return 10
        i-=1;j-=1
        return 2-int(i%18//6==j%18//6) if i//18!=j//18 else (L,R)[i//18][2][i%18][j%18]
    table={}
    for b in range(128):
        u=0
        for i,c in enumerate(thin):
            if b>>i&1:u^=c
        sites=[i for i in range(37)if u>>i&1];m=sum(K(i,0)for i in sites);v=sum(K(i,j) for i in sites for j in sites)
        assert m%2==0 and v%4==0
        table[b]=(v-2*m)//4%2
    print('old mod2 rank',28,'Arf',arf,'radical dimension',len(U),'binary boundary',len(thin),'mod8 obstruction',Counter(table.values()))
    good=[b for b in table if not table[b]]
    print('allowed annihilator candidates',good)
    print('basis old feature masks',thin)
    # independent null mode test set D must be a vector space in the zero locus (not necessarily linear).
    return thin,good,X
if __name__=='__main__':main()
