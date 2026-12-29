#!/usr/bin/env python3
"""Integer bright-graph reconstruction. Input, when supplied, is a 70-by-70 binary JSON adjacency matrix."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import argparse,json,random
def tr(A):return list(map(list,zip(*A)))
def mm(A,B):return [[sum(x*y for x,y in zip(a,b))for b in tr(B)]for a in A]
def rank(A,p):
 A=[[x%p for x in a]for a in A];j0=0
 for j in range(len(A[0])):
  i=next((i for i in range(j0,len(A))if A[i][j]),None)
  if i is None:continue
  A[j0],A[i]=A[i],A[j0];u=pow(A[j0][j],-1,p)
  for i in range(j0+1,len(A)):
   t=A[i][j]*u%p
   if t:A[i]=[(x-t*y)%p for x,y in zip(A[i],A[j0])]
  j0+=1
 return j0
def require(c,m):
 if not c:raise ValueError(m)
def cliques(adj,size,limit):
 n=len(adj);mask=[sum(1<<j for j in range(n) if i!=j and row[j])for i,row in enumerate(adj)];found=[]
 def go(S,V):
  if len(S)==size:
   found.append(frozenset(S));return
  while V.bit_count()>=size-len(S) and len(found)<=limit:
   b=V&-V;V-=b;i=b.bit_length()-1;go(S+[i],V&mask[i])
 go([],(1<<n)-1)
 require(len(found)==limit,f'expected exactly {limit} cliques of size {size}, got {len(found)} or more')
 return found
def parts(n,u):
 require(all(n[i][i]==3 and u[i][i]==2 for i in range(70)),'station diagonal')
 require(all(0<=u[i][j]<=2 and 0<=n[i][j]<=2 for i,j in combinations(range(70),2)),'station codegrees')
 cells=[];done=set()
 for i in range(70):
  if i in done:continue
  pair=[j for j in range(70)if u[i][j]==2]
  require(i in pair and len(pair)<=2 and not(set(pair)&done),'non-cell equivalence class')
  for j in pair:require([k for k in range(70)if u[j][k]==2]==pair,'nontransitive cell')
  cells.append(pair);done.update(pair)
 require(Counter(map(len,cells))=={1:28,2:21},'wrong cell multiplicities')
 rook=[[0]*49 for i in cells]
 for i,j in combinations(range(49),2):
  X={u[x][y]for x in cells[i]for y in cells[j]}
  require(len(X)==1 and X<={0,1},'root label not constant within cells');rook[i][j]=rook[j][i]=X.pop()
 lines=cliques(rook,7,14);first=lines[0];L=[s for s in lines if s==first or not(first&s)];T=[s for s in lines if s not in L]
 require(len(L)==len(T)==7 and all(not(x&y)for fam in (L,T)for x,y in combinations(fam,2)) and all(len(x&y)==1 for x in L for y in T),'invalid line geometry')
 labels=[None]*70;R=[[0]*7 for _ in range(7)]
 for a,x in enumerate(L):
  for b,y in enumerate(T):
   cell=cells[next(iter(x&y))]
   for i in cell:labels[i]=(a,b)
   R[a][b]=int(len(cell)==1)
 require(all(sum(a)==4 for a in R+tr(R)) and mm(R,tr(R))==[[2+2*int(i==j)for j in range(7)]for i in range(7)],'wrong Fano cross design')
 for i,j in combinations(range(70),2):require(u[i][j]==sum(a==b for a,b in zip(labels[i],labels[j])),'rook hosts inconsistent')
 blind=cliques([[int(i!=j and n[i][j]>0)for j in range(70)]for i in range(70)],14,15)
 N=[[int(i in row)for i in range(70)]for row in blind];require(mm(tr(N),N)==n,'pencil intersections do not give blind Gram')
 return labels,R,N
def reconstruct(B):
 require(len(B)==70 and all(len(a)==70 for a in B) and B==tr(B) and all(x in (0,1)for a in B for x in a)and all(sum(a)==9 and a[i]==0 for i,a in enumerate(B)),'not a simple undirected nine-regular graph on 70')
 B2=mm(B,B);B4=mm(B2,B2);M=[[B4[i][j]-8*B2[i][j]-4*B[i][j]+3*int(i==j)-84 for j in range(70)]for i in range(70)]
 require(all(s in (30,36)for s in (M[i][i]for i in range(70))) and sum(M[i][i]for i in range(70))==2352 and mm(M,M)==[[147*x for x in a]for a in M],'invalid projector')
 n=[[3 if i==j else (-M[i][j])%3 for j in range(70)]for i in range(70)];u=[[2 if i==j else 2-B[i][j]-B2[i][j]-n[i][j]for j in range(70)]for i in range(70)]
 labels,R,N=parts(n,u);A=[r+[0]*29 for r in B]+[[0]*99 for _ in range(29)]
 def edge(i,j):A[i][j]=A[j][i]=1
 for i,(a,b) in enumerate(labels):
  edge(i,70+a);edge(i,77+b)
  for k,row in enumerate(N):
   if row[i]:edge(i,84+k)
 for a in range(7):
  for b in range(7):
   if R[a][b]:edge(70+a,77+b)
 require(all(sum(a)==14 for a in A) and mm(A,A)==[[12*int(i==j)+2-A[i][j]for j in range(99)]for i in range(99)],'reconstructed structure is not SRG(99,14,1,2)')
 f=[0]*70+[1]*7+[-1]*7+[0]*15
 require(all(sum(a*b for a,b in zip(row,f))==-4*f[i]for i,row in enumerate(A)),'not a Fano eigenfield')
 return A
def layouts(rem,lo=(0,'')):
 if not rem:yield []
 for k in range(1,rem+1):
  for kind in ('c','p'):
   if (k,kind)<lo or (kind=='c' and k<3):continue
   for t in layouts(rem-k,(k,kind)):yield [(k,kind),*t]
def test():
 R=[[int((j-i)%7 not in(0,1,3))for j in range(7)]for i in range(7)]
 E=[(a,b)for a in range(7)for b in range(7)for k in range(2-R[a][b])]
 U=[[int(a==x)+int(b==y)for x,y in E]for a,b in E]
 D=[[int(b==k)-2*R[a][k]for k in range(7)]for a,b in E]
 assert rank(D,7)==6 and rank(mm(D,tr(D)),7)==5
 st={tuple(sorted((i,j,i^j)))for i in range(1,16)for j in range(1,i)}
 assert len(st)==35
 rng=random.Random(3418)
 for _ in range(10000):
  p=list(range(1,16));rng.shuffle(p);s2={tuple(sorted(p[x-1]for x in t))for t in st}
  if not s2&st:break
 assert not s2&st
 N=[[int(i in t)for t in sorted(st|s2)]for i in range(1,16)]
 W=mm(tr(N),N);assert rank(N,3)==14 and rank(W,3)==13 and mm(N,tr(N))==[[12*int(i==j)+2 for j in range(15)]for i in range(15)]
 labs,recR,recN=parts(W,U)
 assert {tuple(x)for x in N}=={tuple(x)for x in recN}
 mx=0;n=0
 for cs in layouts(6):
  es=[];offset=0
  for l,t in cs:
   for j in range(l):es.append((offset+j,offset+((j+1)%l if t=='c' else j+1)))
   offset+=l+int(t=='p')
  covers=[s for s in combinations(range(offset),3)if all(sum(x in s for x in e)==1 for e in es)and all(sum(x in e for e in es)==2 for x in s)]
  mx=max(mx,len(covers));n+=1
 assert mx==2
 poly=lambda x:x**4-8*x*x-4*x+3
 assert (poly(9),poly(3),poly(-4),poly(-1))==(5880,0,147,0)
 assert 70*9==9**2+6*(2+4)+14+27*9+16*16 and sum([9,-12,-14,81,-64])==0
 # Check direct quartic reduction by four-edge/identity coefficients in order I,B,J,E,V,Z'C²Z.
 T2=(156,-25,2,-1,0,0);twoTU=(0,0,32,-26,-2,0);U2=(0,0,82,12,-1,-1)
 assert tuple(map(sum,zip(T2,twoTU,U2)))==(156,-25,116,-15,-3,-1)
 print('PASS: 49 rook cells, 14 roots, 15 true pencils on 70 simple test triples; 3-/7-Gram ranks 13/5;',n,'six-edge shapes, max avoiding triples',mx,'; spectral and quartic coefficients')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--graph',type=Path);p.add_argument('--output',type=Path);a=p.parse_args()
 if a.graph:
  A=reconstruct(json.loads(a.graph.read_text()));print('PASS: reconstructed and verified a 99-vertex SRG')
  if a.output:a.output.write_text(json.dumps(A,separators=(',',':')))
 else:test()
