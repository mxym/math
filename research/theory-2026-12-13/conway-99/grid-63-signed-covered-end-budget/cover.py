from priced import keep,model,Counter,json,Path
idx,N,C,rhs,ub,eq=model()
NN={}
for n,c in keep:
 if n[0]!='p':continue
 _,d,F0=n
 if 6 in d:continue
 G=[set()for i in d]
 for i,j in F0:G[i].add(j);G[j].add(i)
 def word(i):return tuple(sorted(-d[j]if G[i]&G[j]else d[j]for j in G[i]))
 S=tuple(sorted((d[i],word(i))for i in range(7)if d[i]>=2))
 T=tuple(sorted(word(i)for i in range(7)if d[i]==3 and any(G[i]<=G[j] for j in range(7)if i!=j)))
 E=tuple(sorted(tuple(sorted((d[i],d[j])))+(int(bool(G[i]&G[j])),)for i,j in F0))
 n1=('p',S,E,d.count(0),len(F0),sum(len(G[i]&G[j])for i,j in F0)//3)
 if n1 not in N:continue
 j=N.index(n1)
 NN.setdefault(j,set()).add(T)
Q=sorted({q for L in NN.values()for t in L for q in t})
assert set(NN)=={j for j,n in enumerate(N)if n[0]=='p'}
assert Q==[(-4,-3,2),(-3,-3,2),(2,2,2),(2,2,3),(2,3,3)]
assert all(len(L)==1 for L in NN.values())
import itertools
def covrows():
    for s in range(1,len(Q)+1):
        for q0 in itertools.combinations(Q,s):
            u=len(idx);ub.append(u);idx['cov',q0]=u
            for j,L in NN.items():
                f=min(sum(z in q0 for z in T)for T in L)
                if f:C[j][u]=f
            for j,n in enumerate(N):
                if n[:2]==('line',3) and set(q0)&set(n[3]):C[j][u]=-1

covrows()
assert len(ub)==34 and len(eq)==4392 and len(N)==len(C)==126390
