from pathlib import Path
import os,sys,runpy,subprocess,tempfile,json
from itertools import combinations
P=Path(__file__).resolve().parent
def check(g,marked,w,n):
 a,b=map(int,g.split());G=a<<64|b
 def ed(i,j):return G>>(j*(j-1)//2+i)&1
 B,L,U=zip(*(list(map(int,r.split(':')))for r in marked.split()))
 # Rows +eq, -eq, triple uppers, triple-eight lowers, upper caps, negative lower caps.
 def mk(S):return sum(1<<i for i in S)
 X=[(0,99,1)]+[(1<<i,22,1)for i in range(n)]+[(mk((i,j)),1 if ed(i,j) else 8,1)for i,j in combinations(range(n),2)]
 rows=X+[(m,-v,-1)for m,v,k in X]
 tr=[(mk(T),any(ed(i,j) for i,j in combinations(T,2))) for T in combinations(range(n),3)]
 rows += [(m,1 if single else 4,1)for m,single in tr]+[(m,-3,-1)for m,single in tr if not single]
 nrows=len(rows);tot=0;V=[0]*len(B);seen=set()
 for i,p in w:
  assert type(i)==type(p)==int and p>0 and i not in seen and 0<=i<nrows+2*len(B);seen.add(i)
  if i<nrows:
   m,v,sg=rows[i];tot+=p*v
   for j,b in enumerate(B):
    if b&m==m:V[j]+=p*sg
  else:
   k=i-nrows
   if k<len(B):tot+=p*U[k];V[k]+=p
   else:k-=len(B);tot-=p*L[k];V[k]-=p
 assert min(V)>=0 and tot<0
 return len(w),-tot

def run():
 src=runpy.run_path(str(P/'front.py'));shapes=sorted(src['gen']());G=[src['graph'](x) for x in shapes]
 assert len(G)==len(set(G))==101
 with tempfile.TemporaryDirectory()as tmp:
  exe=Path(tmp)/'marks';subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',P/'marks.cpp','-o',exe],check=True)
  q=subprocess.run([exe],input=''.join(f'{g>>64} {g%(1<<64)}\n'for g in G),text=True,capture_output=True,check=True)
 proof=json.loads((P/'prices.json').read_text());lines=q.stdout.splitlines();assert len(lines)==len(proof)==101
 num=[0,0,0];gaps=[];total=0;cols=0;keep=[]
 for i,(g,l,w) in enumerate(zip(G,lines,proof)):
  s=l.split(maxsplit=2);assert int(s[0])<<64|int(s[1])==g;mk=s[2]if len(s)>2 else ''
  if w is None:keep.append(i);continue
  if w=='NONPSD':assert mk=='NONPSD';num[0]+=1
  elif w=='EMPTY':assert mk=='';num[1]+=1
  else:
   t,z=check(' '.join(s[:2]),mk,w,12);gaps.append(z);num[2]+=1;total+=t;cols+=len(mk.split())
 assert keep==[0,51]and num==[5,27,67]
 assert shapes[0]==(0,9,18,0,9,18)and shapes[51]==(9,18,36,9,18,36)
 print('PASS double six-words:',num,'PSD/empty/strict exclusions; survivors',keep,'terms',total,'columns',cols,'minimum gap',min(gaps))
if __name__=='__main__':run()
