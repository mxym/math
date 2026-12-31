"""Reconstruct every labelled terminal, check the square traces, and explicitly embed the nine-axis obstruction."""
from pathlib import Path
from itertools import combinations,permutations,product
from tempfile import TemporaryDirectory
from collections import Counter
from subprocess import run
import sys
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P))
from verify import M
from finite import boards,orbs
R=range(12)
def masks():
 E=range(7);H=range(7,14)
 def adj(i,j):return (i<7)!=(j<7) and ((i%7+1)&(j%7+1)).bit_count()%2
 Q=[{a,b,c,d}for (a,b),(c,d)in product(combinations(E,2),combinations(H,2))if all(adj(i,j)for i in (a,b)for j in(c,d))]
 W=[next(b for i,j in product(E,H)if not((b:={i,j})&q)and all(not adj(v,w)for v in b for w in b|q))for q in Q]
 out=set()
 def sgn(i,j):return {1 if z<7 else -1 for z in Q[i]&(W[j]|Q[j])}
 for z in permutations(range(21),4):
  opts=[]
  for i,j in combinations(z,2):
   if len(Q[i]&Q[j])>1:break
   a,b=sgn(i,j),sgn(j,i)
   opts.append([v for v in (-1,1)if(not Q[i]&Q[j]or v>0)and any(a<={t}and b<={v*t}for t in (-1,1))])
  else:out.update(product(*opts))
 return out
def tests(g,X):
 deg=[sum(abs(a)==4 for a in row)for row in g];h=sum(deg)//2
 if min(deg)<1 or h<6:raise AssertionError
 dirs=[i for i in R if deg[i]==4]
 roots=[]
 for f in dirs:
  rs=[1 if k==f or g[k][f]>0 else -1 for k in R];adj=[[g[i][j]*rs[i]*rs[j]for j in R]for i in R];arms=[i for i in R if abs(g[f][i])==4]
  t=tuple(adj[i][j]for i,j in combinations(arms,2));assert all(abs(x)==1 for x in t)
  if t not in X:return 'trace'
  roots.append((f,adj))
 if h<=13:
  assert tuple(sorted(Counter(deg).items())) in (
    ((1,12),),((1,10),(2,2)),((1,8),(2,4)),((1,6),(2,6)),((1,5),(2,4),(3,3)),((1,4),(2,2),(3,6)))
  return 'open'
 for f,adj in roots:
  def embed(z):
   if len(z)==9:return True
   return any(embed(z+[i])for i in R if i not in z and all(adj[i][v]==M[len(z)][j]for j,v in enumerate(z)))
  if embed([f]):return 'nine'
 raise AssertionError('unresolved high diagram '+str(g))
def main():
 X=masks();print('four-neighbour patterns',len(X),flush=True)
 A=Counter();allh=Counter();post=Counter();logs=[];w=0
 with TemporaryDirectory()as d:
  exe=Path(d)/'twelve';run(['c++','-O3','-std=c++17',P/'twelve.cpp','-o',exe],check=True)
  for b,num,T in orbs(5):
   w+=num
   for m,lab,rows,root in boards(T,12):
    inp=f'12 5 {m}\n'+lab+'\n'+'\n'.join(rows)+'\n';data=run([exe],input=inp,text=True,capture_output=True,check=True).stdout.splitlines()
    nodes,rest,count,pf=map(int,data.pop().split());assert rest==pf==0 and count==len(data);logs.append((m,count))
    for st in data:
     assert len(st)==66;g=[[0]*12 for _ in R];p=0
     for i in R:
      for j in range(i):g[i][j]=g[j][i]=ord(st[p])-67;p+=1
     outcome=tests(g,X);A[outcome]+=1;h=sum(abs(ord(c)-67)==4 for c in st);allh[h]+=1
     if outcome=='open':post[h]+=1
    print('chart',b,root,m,nodes,count,flush=True)
 assert w==64 and logs==[(477,300),(474,768),(467,1876),(474,768),(467,1876),(425,0),(466,2090),(477,300)] and sum(A.values())==7978 and max(post)==13 and sorted(A.items())==[('nine',70),('open',6134),('trace',1774)]
 print('all strong multiplicities',sorted(allh.items()),'retained',sorted(post.items()),'outcomes',sorted(A.items()),'PASS',flush=True)
if __name__=='__main__':main()
