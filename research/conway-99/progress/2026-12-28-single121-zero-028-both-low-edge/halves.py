from itertools import combinations,combinations_with_replacement
from pathlib import Path
import runpy
def data(G,k):
 b=list(map(int,k));A=G['A'];R=G['row'];lab=G['model'](b)[2];ids=G['ids']
 assert not (set(b)&{7,8})
 res=[(1<<i|1<<j,2-(A[i]>>j&1)-(A[i]&A[j]).bit_count())for i,j in combinations(range(16),2)]
 def group(t):
  a=sorted(m for m,s in lab if s==t);slots=[i for i,s in enumerate(b)if s in(3,4,5,6) and R[s][t]]
  for triple in combinations_with_replacement(a,3):
   if any(sum(m>>i&1 for m in triple)!=1 for i in slots):continue
   if any((u&v).bit_count()>1 for u,v in combinations(triple,2)):continue
   if any(sum(m&ij==ij for m in triple)>c for ij,c in res):continue
   yield triple
 groups=[list(group(t)) for t in(7,8)];c=[]
 for m,t in lab:
  if t!=2:continue
  if all(s!=9 or all((m>>i&1)+sum(A[i]>>j&1 for j,v in enumerate(b)if v in wing)<=2 for wing in ((3,4),(5,6))) for i,s in enumerate(b)):c.append(m)
 out=[k,str(len(c))+' '+' '.join(map(str,c)),' '.join(map(str,A))]
 for g in groups:out+=[str(len(g)),*[' '.join(map(str,r))for r in g]]
 return ('\n'.join(out)+'\n').encode()
def keys(G):
 A=G['A'];out=set()
 for p,q in G['orbs']:
  for b in G['boards'](p,q,(0,)):
   if not set(b).intersection({7,8}):out.add(''.join(map(str,b)))
 assert sorted(out)==['0959599649391399','0969599539491399','0995956939493199','0995965949393199']
 return sorted(out)
if __name__=='__main__':
 G=runpy.run_path(str(Path(__file__).resolve().with_name('native.py')))
 for k in keys(G):print(k,len(data(G,k)))
