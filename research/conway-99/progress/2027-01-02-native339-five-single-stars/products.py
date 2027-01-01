from pathlib import Path
import numpy as np
import sys,json,collections,base64,gzip
lib=Path(sys.argv[1]).resolve()
from hashlib import sha256
for f,z in [('boards.py','c436729c20d20687ecbfc4d4c9848b3cd16b1ab33b4748f6372b431788ff7f62'),('rows.py','a6448251a3911b400950c183e4a2c2da8463b98315ac354d82573eb0ef324ab5'),('proof00.txt','91763a7e80c9692d88d4d1f9026bbc6025cb4c8c3cc7fec72eb4d0478bd372c3')]:
 assert sha256((lib/f).read_bytes()).hexdigest()==z
sys.path.insert(0,str(lib));import boards,rows as E
Gs=list(boards.rec([],list(range(64))));pf=json.loads(gzip.decompress(base64.b64decode((lib/'proof00.txt').read_text())))
Z=[tuple([(-1)**j,-(-1)**j]+[int(k==j)for k in range(5)]+[0])for j in range(5)]
def gram(g):
 de=np.zeros((8,8),dtype='int64');de[:2,:2]=[[39,18],[18,39]];de[7,:7]=de[:7,7]=-33;de[7,7]=99
 t=[1<<i | 3<<(6+2*i) for i in range(1,6)]
 for j in range(5):
  v=4 if (j+1)%2 else 25
  de[0,j+2]=de[j+2,0]=v;de[1,j+2]=de[j+2,1]=29-v
  for k in range(5):de[j+2,k+2]=39 if j==k else 18-7*sum((g[a]&t[k]).bit_count()for a in range(18)if t[j]>>a&1)
 return de
H=collections.Counter();MIR=collections.Counter();n0=[];J=lambda i:[i,6+2*i,7+2*i]
for ix,((L,g),p) in enumerate(zip(Gs,pf)):
 if p[0]!='left':continue
 K=[k for k in [3,4,7,8]if L[k].bit_count()==1]
 if len(K)!=1:continue
 S=E.start(g);M,b,A,ne=E.span(S);F={c:(x,z)for typ,c,x,z in E.fields(S,M)if typ==(3,39)}
 buckets=[[k for k,m in enumerate(M)if m&63==r]for r in set(m&63 for m in M)]
 fs=[c for c,(x,z) in F.items()if min(x)<-1 or any(all(z[k]==-2 for k in h)for h in buckets)]
 a,b=boards.blocks[K[0]];G=gram(g)
 assert a in (2,4) and b in (1,3,5)
 for i,j in [(a,b),(b,a)]:
  u=(i+3)%6;xv=F[Z[i-1]][0];yv=F[Z[j-1]][0]
  B=J(j);C=J(u);v=next(t for t in B[1:] if not (g[t]&(3<<(6+2*i))))
  assert list(xv[B]).count(1)==1 and xv[v]==1 and list(xv[B]).count(0)==2 and all(yv[k]==0 for k in B)
  assert xv[u]==1 and all(xv[k]==0 for k in C[1:]) and all(yv[k]==-1 for k in C)
  assert not any((g[h]>>t)&1 for h in B for t in C)
  assert not u or g[C[1]]&(1<<C[2]);assert (g[C[1]]>>C[2]&1)==int(u!=0)
  MIR[i%2,bool(u),bool(fs)]+=1
 if not fs:
  assert (a+3)%6 and (b+3)%6;n0.append(ix);continue
 KK=[(int(np.array(c)@G@Z[a-1]),int(np.array(c)@G@Z[b-1]))for c in fs]
 H[tuple(KK)]+=1
assert len(Gs)==len(pf)==778
assert n0==[312,315,327,329,330,339,340,342,349,351]
assert H=={((11,4),):46,((11,4),(18,18)):8}
assert sum(MIR.values())==128 and not MIR[0,False,True] and not MIR[1,False,False]
print('64 real one-partial boards',H,'mark-free labels',n0,'two directed roles per board:',sorted(MIR.items()))
