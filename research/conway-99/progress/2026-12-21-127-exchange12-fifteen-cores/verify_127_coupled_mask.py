"""Integer replay for coupled-mask exclusion, no solver."""
import base64, gzip, json
from itertools import combinations
from u127_same_positive_matching import G
from verify_127_outer_mask import system

EXPECT = {4:(174,13577,12427,-1490),5:(176,13896,12566,-2309),
          8:(198,17468,14902,-8948),14:(203,18273,15257,-4450),
          20:(191,16259,14171,-3445),21:(190,16060,14094,-9014),
          25:(189,15919,14037,-8235),26:(189,15838,14019,-7681),
          28:(185,15046,13352,-6093)}

def verify_one(i, blob):
    (E,cores),=[(E,B) for E,_,B in G if B]
    B=cores[i]
    columns,d,tcounts=system(E,B)
    N=len(columns); R=len(d)
    assert R==270
    Y,Z=json.loads(gzip.decompress(base64.b64decode(blob,validate=True)))
    assert len({j for j,w in Y})==len(Y) and len({j for j,w in Z})==len(Z)
    assert all(isinstance(j,int) and isinstance(w,int) and 0<=j<R+19*N for j,w in Y)
    assert all(isinstance(j,int) and isinstance(w,int) and w>=0 for j,w in Z)
    y=dict(Y); z=dict(Z)
    old=[set() for _ in range(15)]
    for u,v in E:old[u].add(v);old[v].add(u)
    for v,ns in enumerate(B,7):
        for u in ns:old[v].add(u);old[u].add(v)
    masks=[]
    for col in columns:
        t,=[t for t in range(4) if col[20*t]]
        S=tuple(j for j in range(15) if col[20*t+1+j])
        ds=tuple(col[20*t+16:20*t+20])
        masks.append((t,S,ds))
    K={}
    edgemin=None
    num_edges=0
    freq_minus=[0]*N
    def edge_end(a,b):
        t,S,ds=masks[b]
        v=y.get(R+19*a+t,0)+sum(y.get(R+19*a+4+j,0) for j in S)
        for j,k in combinations(S,2):
            w=(a,j,k)
            if w not in K:
                row=len(K)
                K[w]=row
                freq_minus[a]+=z.get(row,0)
            v+=z.get(K[w],0)
        return v
    for a,(ta,sa,da) in enumerate(masks):
        for b in range(a,N):
            tb,sb,db=masks[b]
            if not da[tb] or not db[ta] or len(set(sa).intersection(sb))>1:
                continue
            v=edge_end(a,b)
            if b!=a:
                v+=edge_end(b,a)
            num_edges+=1
            edgemin=v if edgemin is None else min(edgemin,v)
    assert all(0<=j<len(K) for j,w in Z)
    freqmin=None
    for a,(ta,sa,da) in enumerate(masks):
        q=[2-(j in sa)-len(old[j].intersection(sa)) for j in range(15)]
        assert min(q)>=0
        v=sum(w*columns[a][j] for j,w in Y if j<R)-freq_minus[a]
        v-=sum(y.get(R+19*a+t,0)*da[t] for t in range(4))
        v-=sum(y.get(R+19*a+4+j,0)*q[j] for j in range(15))
        freqmin=v if freqmin is None else min(freqmin,v)
    rhs=sum(d[j]*w for j,w in Y if j<R)
    assert N>0 and edgemin>=0 and freqmin>=0 and rhs<0
    assert (N,num_edges+N,len(K),rhs)==EXPECT[i]
    print(i,N,num_edges+N,len(K),freqmin,edgemin,rhs)

if __name__=='__main__':
    from q127_coupled_cert import CERT_GZIP_B64
    from q127_coupled_next import CERT_GZIP_B64 as NEXT
    assert set(CERT_GZIP_B64).isdisjoint(NEXT)
    assert set(CERT_GZIP_B64) | set(NEXT) == set(EXPECT)
    for i,blob in {**CERT_GZIP_B64, **NEXT}.items():verify_one(i,blob)
