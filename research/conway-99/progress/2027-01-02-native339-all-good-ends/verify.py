"""Check all good incidences, including multiple partials on the same board."""
from pathlib import Path
from hashlib import sha256
import sys,base64,json,gzip
from collections import Counter
from itertools import combinations
if not __debug__:raise RuntimeError('assertions required')
here=Path(__file__).resolve().parent
p=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else here.parent/'2027-01-02-native339-five-matched-fork'
for f,h in [('boards.py','c436729c20d20687ecbfc4d4c9848b3cd16b1ab33b4748f6372b431788ff7f62'),('proof00.txt','91763a7e80c9692d88d4d1f9026bbc6025cb4c8c3cc7fec72eb4d0478bd372c3')]:
    assert sha256((p/f).read_bytes()).hexdigest()==h
sys.path.insert(0,str(p))
import boards
def T(i):return [i,6+2*i,7+2*i]
def sign(i):return (-1)**i
def check():
 prior=json.loads(gzip.decompress(base64.b64decode((p/'proof00.txt').read_text())))
 tab=list(boards.rec([],list(range(64))))
 assert len(prior)==len(tab)==778
 c=Counter();d=Counter();good=0
 for (L,g),status in zip(tab,prior):
    if status[0]!='left':continue
    edges=[boards.blocks[h] for h in (3,4,7,8) if L[h].bit_count()==1];c[len(edges)]+=1
    def adj(i,j):return (g[i]>>j)&1
    w=[sign(i)for i in range(6)]+[sign(i)for i in range(6)for _ in (0,1)]
    def value(i,v):return 3*int(v in T(i))-sum(adj(v,x)for x in T(i))-sign(i)*w[v]
    deg=Counter(i for e in edges for i in e)
    full=sum(2 if (i!=3 and j!=3) else 1+int(deg[3]>1) for i,j in edges)
    if len(edges)>1:assert full>=3
    for i,j in edges:
     for a,b in [(i,j),(j,i)]:
        k=(a+3)%6
        if not k:continue
        X,Y,V=map(T,(a,b,k))
        assert len(set(X+Y+V))==9
        for tr in (X,Y,V):assert all(adj(i,j)for i,j in combinations(tr,2))
        assert not any(adj(i,j)for i in Y for j in V)
        assert all(value(a,v)==0 for v in X)
        for tr in (Y,V):
            assert sorted(sum(adj(v,i)for i in X)for v in tr)==[0,1,1]
            assert [value(a,v)for v in tr]==[1-sum(adj(v,i)for i in X)for v in tr]
        assert sorted((sum(adj(v,x)for x in Y),sum(adj(v,x)for x in V))for v in X)==[(0,1),(1,0),(1,1)]
        assert all(value(b,v)==0 for v in Y) and all(value(b,v)==-1 for v in V)
        d[len(edges)]+=1;good+=1
 assert c=={0:5,1:64,2:165,3:66,4:13}
 assert d=={1:95,2:499,3:303,4:78} and good==975
 print('PASS: retained boards by partial count',sorted(c.items()),'good incidences',sorted(d.items()),'total',good)
def caps():
 assert max(min((16+d)//2,16-d)for d in range(9))==10
 assert 9*4+2*36*2-6*22==48
 assert 2*(4*1+2*4)==24
 assert 8*4+8==40 # gross capacity with eight weak vertices and one designated exception
 assert max(8*3+8,4*3+4*4+8,3*3+5*4+5)<3*16-10
 assert 5*7 < 3*16-10
 print('PASS: at most 15 five-mates for up to nine eligible receipts with at most one strong, Q=0')
if __name__=='__main__':check();caps()
