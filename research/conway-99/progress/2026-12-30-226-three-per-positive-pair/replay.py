"""Independent integer tests; the earlier all-rank half-distance-11 exclusion is used."""
from collections import Counter
from pathlib import Path
import subprocess, sys, tempfile, os
SRC=Path(__file__).resolve().parent
def psd(mat):
 a=[v[:] for v in mat];n=len(a);last=1
 for k in range(n):
  p=a[k][k]
  if p<0:return False
  if not p:
   if any(a[k][k+1:]):return False
   continue
  for i in range(k+1,n):
   for j in range(i,n):
    val=p*a[i][j]-a[k][i]*a[k][j]
    assert not val%last
    a[i][j]=val//last
  last=p
 return True
def verify(line):
 arr=list(map(int,line.split()));assert len(arr)==56
 sk,mx,my=arr[:3];g=arr[3:31];v=arr[31:35];hist=arr[35:];n=28
 assert all(h.bit_count()==15 for h in v) and all(g[i]>>i&1==0 for i in range(n))
 fsites=[i for i in range(n)if i not in (24,25)]; pos=3<<24;allcap=3<<26
 d=[[0]*4 for k in range(4)]
 for i in range(4):
  for j in range(i):
   c=sum(hist[k]for k in range(1,16)if k>>i&1 and k>>j&1)
   if i//2==j//2:c+=hist[16+i//2]
   s=24-(v[i]&v[j]).bit_count()-c;assert 14<=s<=17
   d[i][j]=d[j][i]=s
 mat=[[27*(k==l)+1-9*(g[k]>>l&1)for l in fsites]+[14-63*(w>>k&1)for w in v]for k in fsites]
 mat.extend([[mat[q][26+i]for q in range(26)]+[63*(26-d[i][j])-308 for j in range(4)]for i in range(4)])
 if not psd(mat):return (sk,0,0)
 # Every surviving signature requires a cap-adjacent common isolate of mothers 0,1.
 assert hist[16]>=1
 root,cap,omitted=(24,26,27)
 def bits(x):return [j for j in range(n)if x>>j&1]
 def ports(h):
  return [(1<<cap)|(1<<i)for i in bits(g[h])if i!=cap and i!=omitted and not g[cap]>>i&1 and (g[i]&g[cap]).bit_count()==1]
 seen=0
 for x in ports(24):
  for y in ports(25):
   m=x|y;nbr=bits(m)
   # Exact labels must give one legitimate formal exterior site of sign (--00).
   if any((g[i]&g[j]).bit_count()+(g[i]>>j&1)>=2 for i in nbr for j in nbr if i<j):continue
   if any((m&g[i]).bit_count()+(m>>i&1)>2 for i in range(n)):continue
   if any((m&v[i]).bit_count()>(4 if i>=2 else 0)for i in range(4)):continue
   if any(4+4*((pos>>k&1)-(w>>k&1))+(pos&g[k]).bit_count()-(g[k]&w).bit_count()<=0 for k in nbr for w in v[:2]):continue
   q=[1-9*(m>>j&1)for j in fsites]+[-49,-49,14,14];seen+=1
   assert not psd([r+[z]for r,z in zip(mat,q)]+[q+[28]])
 return (sk,1,seen)
def main():
 with tempfile.TemporaryDirectory()as tmp:
  tmp=Path(tmp)
  for source,out in [('parents.py','shapes'),('symmetry.py','autos')]:
   with (tmp/out).open('w') as f:subprocess.run([sys.executable,'-IB',str(SRC/source)],cwd=tmp,stdout=f,check=True)
  exe=tmp/'gen';subprocess.run([os.getenv('CXX','c++'),'-std=c++17','-O2',str(SRC/'generate.cpp'),'-o',str(exe)],cwd=tmp,check=True)
  with (tmp/'shapes').open() as a:p=subprocess.run([str(exe)],cwd=tmp,stdin=a,text=True,capture_output=True,check=True)
  stats=[t.split()for t in p.stderr.splitlines()];assert [int(t[1])for t in stats]==list(range(59))
  cnt=[sum(int(t[i])for t in stats)for i in (3,5,7,9,11,13)]
  h=Counter();keep=[]
  for line in p.stdout.splitlines():
   sk,t,q=verify(line);h[sk,t]+=1
   if t:keep.append((sk,q))
  print('59 domains; populated matching skeletons, labelled quartets, quotiented near boards after distance-edge cutoff, left, joined, joint projection signatures:',cnt)
  print('indefinite near Gram:',sum(k for (i,t),k in h.items()if not t),'positive-semidefinite near charts with no required common isolate:',keep)
  assert cnt[-3:]==[104,41,127] and sum(h.values())==127 and len(keep)==8
  print('PASS: all candidates excluded over the reals using integer arithmetic')
if __name__=='__main__':main()
