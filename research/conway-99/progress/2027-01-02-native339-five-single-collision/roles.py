from pathlib import Path
import sys,json,collections,base64,gzip
from hashlib import sha256
src=Path(sys.argv[1]).resolve()
for f,z in {'boards.py':'c436729c20d20687ecbfc4d4c9848b3cd16b1ab33b4748f6372b431788ff7f62','rows.py':'a6448251a3911b400950c183e4a2c2da8463b98315ac354d82573eb0ef324ab5'}.items():assert sha256((src/f).read_bytes()).hexdigest()==z
sys.path.insert(0,str(src));import rows as E,boards
Gs=list(boards.rec([],list(range(64))))
pf=json.loads(gzip.decompress(base64.b64decode((src/'proof00.txt').read_text())))
assert len(Gs)==len(pf)==778 and sum(x[0]=='left' for x in pf)==313
assert sha256((src/'proof00.txt').read_bytes()).hexdigest()=='91763a7e80c9692d88d4d1f9026bbc6025cb4c8c3cc7fec72eb4d0478bd372c3'
low=[]
for idx,(p,(L,g)) in enumerate(zip(pf,Gs)):
 if p[0]!='left':continue
 s=E.start(g);M,b,A,ne=E.span(s);F=[(x,z)for typ,c,x,z in E.fields(s,M) if typ==(3,39)]
 buckets=[[k for k,m in enumerate(M) if m&63==rm]for rm in set(m&63 for m in M)]
 marks=[(x,z) for x,z in F if min(x)<-1 or any(all(z[k]==-2 for k in h)for h in buckets)]
 clash=bool(marks and any(any(x!=marks[0][0]) for x,z in marks))
 xx,zz=marks[0] if marks else ([9]*18,[9]*len(M))
 double=any(min(x)<-1 for x,z in F)
 ex=[(m,int(zz[i]),int(not double and all(z[i]>=-1 for x,z in F)))for i,m in enumerate(M) if (m&63).bit_count()==1]
 mark=[k for k in (3,4,7,8)if L[k].bit_count()==1]
 print(idx,len(mark),*mark,*g,int(clash),int(bool(marks)),*xx,len(ex),*[val for x in ex for val in x],flush=True)

