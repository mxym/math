"""Check the root C4's non-prismatic directions on the pinned grid catalogue."""
import ast,base64,zlib,json,collections
from pathlib import Path
src=ast.parse(Path(__file__).with_name("verify.py").read_text())
rows=[n.value for n in src.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="SOURCE" for t in n.targets)]
assert len(rows)==1
sources=ast.literal_eval(rows[0])
labs=lambda t:json.loads(zlib.decompress(base64.b85decode(t)))
for b,raw in enumerate(sources):
 counts=collections.Counter()
 for i,f,j,g,r,T,U in labs(raw):
  n=len(T[0]);N=T[0]+[v<<n for v in U[0]];p=T[1+f]|U[1+g]<<n;q=T[2-f]|U[2-g]<<n
  hats=[i for i in range(35)if (p&q)>>i&1]; assert len(hats)==2
  zp=[2-((p>>i)&1)-(v&p).bit_count() for i,v in enumerate(N)]
  zq=[2-((q>>i)&1)-(v&q).bit_count() for i,v in enumerate(N)]
  ga=8-sum(zp[i]for i in range(35)if q>>i&1)
  un=op=lk=0
  for h,k in [hats,hats[::-1]]:
   x=N[h]&p;y=N[k]&q;assert x.bit_count()<=1 and y.bit_count()<=1
   if x and y:
    if N[x.bit_length()-1]&y:lk+=1
    else:op+=1
   elif not x and not y and ga==0:op+=1
   elif (not x and y and zp[y.bit_length()-1]==0) or (x and not y and zq[x.bit_length()-1]==0):op+=1
   else:un+=1
  counts[(ga,op,lk,un)]+=1
 print(b,sorted(counts.items()));v=[sum(k for (ga,o,lk,un),k in counts.items()if o==j)for j in range(3)];assert v==[[0,32,16],[0,74,58],[0,101,43]][b]

