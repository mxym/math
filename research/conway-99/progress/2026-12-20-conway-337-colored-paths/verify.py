"""Run python3 verify.py certificates.json. No dependency outside Python 3.8+."""
import itertools,json,sys
from collections import Counter
def canon(paths): return tuple(sorted(min(tuple(p),tuple(reversed(p))) for p in paths))
def typelist():
 paths=[p for r in (1,2,3,4) for p in itertools.product(range(3),repeat=r)
        if p<=p[::-1] and all(x!=y for x,y in zip(p,p[1:]))
        and all(not (b==0 and a==c or b!=0 and a==c==0) for a,b,c in zip(p,p[1:],p[2:]))]
 def gen(i,left,four,P):
  if not sum(left):
   z=canon(P); mirror=canon([[(3-v if v else 0) for v in Q] for Q in P])
   if z<=mirror and len(P)>=4:yield z
   return
  for j in range(i,len(paths)):
   p=paths[j];r=[left[t]-p.count(t) for t in range(3)]
   if min(r)>=0 and not(four and len(p)==4):yield from gen(j,r,four or len(p)==4,P+[p])
 return sorted(gen(0,[2,4,4],False,[]),key=lambda t:(10-len(t),t))
def matrix(P):
 E=[[0]*16 for _ in range(16)];G=[set()for _ in range(12)];C=set();L=set();R=set(); groups=[C,L,R];n=[1]*12+[8,8,17,54];g=10-len(P);k=2
 def edge(i,j):G[i].add(j);G[j].add(i);E[i][j]=E[j][i]=1
 for path in P:
  for j,c in enumerate(path):
   groups[c].add(k)
   if c!=2:edge(0,k)
   if c!=1:edge(1,k)
   if j:edge(k-1,k)
   k+=1
 cl=sum(len(G[v]&L)for v in C);cr=sum(len(G[v]&R)for v in C)
 E[0][12]=E[1][13]=8
 for i in range(2,12):
  E[i][12]=2-E[i][0]-len(G[i]&(C|L));E[i][13]=2-E[i][1]-len(G[i]&(C|R))
  E[i][14]=6+len(G[i]-{0,1})-2*len(G[i]&{0,1})
  E[i][15]=14-sum(E[i][:15])
 for i in range(12):
  for j in range(12,16):E[j][i]=E[i][j]
 E[12][12]=2*(1+cl);E[13][13]=2*(1+cr);E[12][13]=E[13][12]=6+g
 E[12][14]=E[14][12]=14-cl-g;E[13][14]=E[14][13]=14-cr-g;E[14][14]=2*(g+1)
 for i in range(12,16):E[i][15]=E[15][i]=14*n[i]-sum(E[i][:15])
 assert E==list(map(list,zip(*E))) and all(sum(E[i])==14*n[i] for i in range(16))
 return E,G,(C,L,R),n
def allrows(P):
 E,G,(C,L,R),n=matrix(P);g=10-len(P)
 pairs=list(itertools.combinations_with_replacement(range(16),2));cols=[]
 for f in range(4):
  for mask in range(1024):
   S={k+2 for k in range(10) if mask>>k&1}
   if f<2:S.add(f)
   if any(int(j in G[i])+len(G[i]&G[j])>=2 for i,j in itertools.combinations(S,2)):continue
   d=[int(i in S)for i in range(12)]
   if any(d[i]+len(G[i]&S)>2 or d[i]>E[i][12+f] for i in range(12)):continue
   a=2-d[0]-len(S&(C|L));b=2-d[1]-len(S&(C|R))
   h=(6 if f==3 else 2+d[0]+d[1])-len(S&C)-a-b;z=14-len(S)-a-b-h
   if min(a,b,h,z)<0 or f==2 and (h>2 or len(S)!=2+h):continue
   d.extend([a,b,h,z])
   col=[0]*(4*17);col[f*17:(f+1)*17]=[1,*d];col+= [d[i]*d[j]for i,j in pairs]+[int(f==2 and h==2)]
   cols.append(col)
 rhs=[]
 for f in range(4):rhs+=[n[12+f],*E[12+f]]
 rhs += [12*n[i]*(i==j)-E[i][j]+2*n[i]*n[j]-sum(E[k][i]*E[k][j]for k in range(12))for i,j in pairs]
 rhs += [2 if g==6 else 3]
 return cols,rhs
def main(fname):
 T=typelist();A=json.load(open(fname));n=Counter();c=Counter()
 for P in T:n[10-len(P)]+=1
 for j,vec in A.items():
  P=T[int(j)];G,d=allrows(P)
  assert all(isinstance(i,int) and 0<=i<len(d) and isinstance(k,int) for i,k in vec)
  assert len({i for i,k in vec})==len(vec) and dict(vec).get(len(d)-1,0)>=0
  dot=lambda v:sum(k*v[i]for i,k in vec)
  assert min(map(dot,G))>=0 and dot(d)<0,(j,dot(d))
  c[10-len(P)]+=1
 print('By g: (candidates, proved impossible)')
 print([(n[i],c[i])for i in range(7)])
 assert list(map(n.get,range(7)))==[1,2,7,16,33,50,42] and c=={5:10,6:14}
if __name__=='__main__':main(sys.argv[1])
