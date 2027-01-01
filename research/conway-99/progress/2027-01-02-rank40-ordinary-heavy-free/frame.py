from pathlib import Path
import subprocess as sp
def pivots(a,p=101):
 a=[row[:] for row in a];r=0;cols=[]
 for j in range(len(a[0])):
  z=next((k for k in range(r,len(a))if a[k][j]%p),None)
  if z is None:continue
  a[r],a[z]=a[z],a[r];d=pow(a[r][j],-1,p)
  for k in range(r+1,len(a)):
   t=a[k][j]*d%p
   for l in range(j,len(a[0])):a[k][l]=(a[k][l]-t*a[r][l])%p
  r+=1;cols.append(j)
 return cols
def verify(C,exe):
 assert len(C)==25
 c,=[i for i,row in enumerate(C)if all(abs(x)==2 for x in row)]
 sign=[q//2 for q in C[c]];E=[14 if i==c else 7 for i in range(25)];w0=[14//d for d in E]
 N=[[E[i]*int(i==j)-x*sign[i]*sign[j] for j,x in enumerate(row)]for i,row in enumerate(C)]
 # N diag(1/(2E)) N=N; trace of the associated orthogonal projector =9.
 for i in range(25):
  for j in range(25):assert sum(N[i][k]*N[k][j]*(14//E[k])for k in range(25))==28*N[i][j]
 assert sum(N[i][i]*(14//E[i])for i in range(25))==28*9
 assert sum(w0)==49
 idx=pivots(N);assert len(idx)==9
 pts=[[row[i]for i in idx]for row in N]
 data=''.join(' '.join(map(str,row))+'\n' for row in pts)
 out=sp.run([str(exe)],input=data,check=True,text=True,stdout=sp.PIPE).stdout.strip()
 assert out=='Hilbert 2: 25, 3: 26, 4: 25'
 return out
