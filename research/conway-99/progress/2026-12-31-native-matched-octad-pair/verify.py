from pathlib import Path
import sys,json
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from gram import sch
from itertools import combinations,product,permutations
def prof():
 q={0:17};q.update({1<<i|16<<j:1 if i==j else 6 for i in range(4)for j in range(4)});q.update({a|16*(15^a):1 for a in range(16)if a.bit_count()==2});return q
def pieces():
 q=prof();G=[sum(1<<j for j in range(8)if i!=j and sum(v for m,v in q.items()if m>>i&m>>j&1)==1)for i in range(8)]
 good={1<<i|16<<j for i in range(4)for j in range(4)if i!=j}|{a|16*(15^a)for a in range(16)if a.bit_count()==2}
 out=[]
 for i,j in [(0,1),(0,4),(0,5)]:
  p=[i,j]+[v for v in range(8)if v not in(i,j)];trans=lambda m:sum((m>>v&1)<<k for k,v in enumerate(p))
  out.append(([trans(G[v])for v in p],sorted(trans(s)for s in good),{trans(b):h for b,h in q.items()}))
 return out
def fill(A,B):
 a,x,q=A;b,y,p=B
 if (a[0]^b[0])&2:return
 rows=[[v>>2 for v in y if v&3==a[i]&3]for i in range(2,8)];cols=[[v>>2 for v in x if v&3==b[i]&3]for i in range(2,8)]
 def rec(k,u,C):
  if k==6:yield tuple(u);return
  for z in rows[k]:
   d=[[v for v in c if (v>>k^z>>j)&1==0]for j,c in enumerate(C)]
   if all(d):yield from rec(k+1,u+[z],d)
 yield from rec(0,[],cols)
def data(A,B,f):
 a,x,q=A;b,y,p=B;U=[[0]*14 for i in range(14)]
 for i,j in product(range(8),repeat=2):
  U[i][j]=22 if i==j else 1 if a[i]>>j&1 else 8;U[i+6*(i>=2)][j+6*(j>=2)]=22 if i==j else 1 if b[i]>>j&1 else 8
 for i,j in product(range(6),repeat=2):U[2+i][8+j]=U[8+j][2+i]=1 if f[i]>>j&1 else 8
 H=[[(9*u-44)//7 for u in row]for row in U];z,d,_=sch(H)
 K=[a|(b>>2)<<8 for a in q for b in p if (a^b)&3==0];K=[b for b in K if z(b)is not None];cap=[min(q[b&255],p[(b&3)|((b>>8)<<2)])for b in K]
 rows=[];T=[];E=[]
 def eq(m,h,n):E.append((m,h,n))
 for a,h in q.items():eq(255,a,h)
 for a,h in p.items():eq(3|((255>>2)<<8),(a&3)|((a>>2)<<8),h)
 for i in range(2,8):
  for j in range(8,14):m=1<<i|1<<j;eq(m,m,U[i][j])
 for s in (1,-1):rows.extend((m,h,s,s*n)for m,h,n in E)
 for i,j,l in combinations(range(14),3):
  v=min(U[i][j],U[i][l],U[j][l]);m=1<<i|1<<j|1<<l;rows.append((m,m,1,1 if v==1 else 4))
  if v==8:rows.append((m,m,-1,-3))
 return K,cap,rows,H,U
def check(A,B,f,p):
 K,cap,rows,H,U=data(A,B,f);cuts,w,g=p;v=[0]*len(K);rhs=0
 for j,a in w:
  assert type(j)==type(a)==int and a>0 and j>=0
  if j<len(rows):
   m,h,s,t=rows[j];rhs+=a*t
   for l,b in enumerate(K):v[l]+=a*s*((b&m)==h)
  else:
   k,d=cuts[j-len(rows)];I=[i for i in range(14)if i!=k];assert 0<=k<14 and len(d)==13 and all(type(c)==int for c in d)
   h=sum(d[i]*d[j]*(27*H[h][l]+H[k][h]*H[k][l]+18*(U[k][h]+U[k][l])-88)for i,h in enumerate(I)for j,l in enumerate(I))
   rhs+=a*h
   for l,b in enumerate(K):
    if b>>k&1:v[l]+=81*a*sum(d[i]*(b>>ii&1)for i,ii in enumerate(I))**2
 gap=sum(min(0,c)*h for c,h in zip(v,cap))-rhs;assert gap==g>0
 return len(K),len(w),gap
def main():
 A=pieces();pr=json.loads((D/'prices.json').read_text());n=0;used=set();op=[];st=[]
 for i,a in enumerate(A):
  for j,b in enumerate(A):
   for f in fill(a,b):
    n+=1;key=str((i,j,f))
    if key in pr:st.append(check(a,b,f,pr[key]));used.add(key)
    else:op.append((i,j,f))
 assert used==set(pr)and len(used)==121 and n==127 and len(op)==6
 e0={tuple(sum((1<<j if pi[i]==j else 8<<j)for j in range(3))for i in range(3))for pi in permutations(range(3))}
 for i,j,f in op:assert i==j==1 and tuple(f[:3])in e0 and all(x^y==63 for x,y in zip(f[:3],f[3:]))
 print('PASS 127 pair diagrams, 121 strict prices:',sum(r[0]for r in st),'columns,',sum(r[1]for r in st),'positive terms, min',min(r[2]for r in st),'; six named permutations, one necessary matched-pair type')
if __name__=='__main__':main()
