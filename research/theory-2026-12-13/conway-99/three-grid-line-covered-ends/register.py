def atlas(jseq,B,sign):
    # 0 x 1 y 2 z;3..20 visible;21-24 u0,u1,v0,v1
    def J(k,o,b):return 3+6*k+2*o+b
    G=[[0,1,2]+[J(k,o,b)for b in (0,1)for o in range(3)]for k in range(3)]
    S={};n=25
    for a in [0,1]:
        for i in range(3):
            for u in (0,1):
                for b in (0,1):
                    if a and u and i in jseq and b==B[jseq.index(i)]:
                        S[a,i,u,b]=S[0,jseq.index(i),1,0]
                    else:S[a,i,u,b]=n;n+=1
            G.append([a,J(i,a,0),J(i,a,1)]+[t for u in (0,1)for t in (21+2*a+u,S[a,i,u,0],S[a,i,u,1])])
    mem=[0]*n;adj=[0]*n
    def edge(a,b):adj[a]|=1<<b;adj[b]|=1<<a
    for i,O in enumerate(G):
        for j,x in enumerate(O):
            mem[x]|=1<<i
            for k,y in enumerate(O):
                if j!=k and (j//3==k//3 or j%3==k%3):edge(x,y)
    edge(21,23)
    edge(24,S[0,2,0,sign[0]])
    edge(22,S[1,3-sum(jseq),0,sign[1]])
    return G,mem,adj
if __name__=='__main__':
 for t in range(16):
    s=(1,2)if t//8 else (1,0)
    G,M,A=atlas(s, ((t>>2)&1,(t>>1)&1),(0,t&1))
    assert len(M)==47
    print(t,*[sum(1<<v for v in row)for row in G],*M,*A)

