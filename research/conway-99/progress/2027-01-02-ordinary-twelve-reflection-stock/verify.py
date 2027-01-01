import sys,math,tempfile,subprocess,argparse
from pathlib import Path
from hashlib import sha256
from itertools import combinations
from collections import Counter
here=Path(__file__).resolve().parent
def classify(S,g):
 G=[[16*(i==j)for j in range(12)]for i in range(12)];it=iter(map(int,g))
 C=[]
 for i in range(12):
  for j in range(i):
   G[i][j]=G[j][i]=v=next(it);t=2+2*((S[i]&S[j]).bit_count())-v
   assert t in (0,1,2)
   if t:C.append((i,j,t))
 d=[sum(v for i,j,v in C if k in(i,j)) for k in range(12)];assert max(d)<=8
 hits={n:set()for n in (16,18,20,22,24,26)};bad=set()
 def take(I,k,op=False):
  a=[0]*12
  for i in I:a[i]=1
  if op:a[I[1]]=-1
  sm=sum(a);p=sm-4*k
  prod=tuple(sum(a[i]*G[i][j] for i in I)-14*k for j in range(12))
  norm=sum(a[i]*prod[i]for i in I)-14*k*sm+56*k*k
  if norm>26:return
  val=[abs(p)]+[abs(k-sum(a[i]for i in I if S[i]>>j&1))for j in range(12)];e=2*sum(x*x for x in val)+sum((8-d[i])*a[i]**2 for i in I)
  side=val+[abs(a[i])for i in I if d[i]<8]
  for i,j,v in C:side.append(abs(a[i]-a[j]));e+=v*(a[i]-a[j])**2
  assert e==norm
  mx=max(side)
  if 0<norm<14:bad.add(('short',norm))
  if norm<=24 and mx>1:bad.add(('double',norm))
  if norm==16 and any(4<abs(x)<16 for x in prod):bad.add(('angle',norm))
  if norm==14 and any(abs(x)>4 for x in prod):bad.add(('fano',norm))
  if norm in hits and mx<=1:
   key=prod+(14*sm-56*k,);hits[norm].add(min(key,tuple(-x for x in key)))
 for i,j in combinations(range(12),2):take((i,j),0,True)
 for n in (3,4,5,7,8,9,12):
  for I in combinations(range(12),n):take(I,(n+2)//4)
 return bad,tuple(len(hits[n])for n in (16,18,20,22,24,26))
def main():
 if not __debug__:raise RuntimeError('run with assertions')
 p=argparse.ArgumentParser();p.add_argument('--up',type=Path,default=here.parent/'2027-01-02-ordinary-twelve-endpoint');p.add_argument('--checkpoint',type=Path,default=here.parent/'2027-01-02-ordinary-twelve-endpoint-seventeen'/'input.txt');a=p.parse_args()
 src=a.up/'gram.cpp';data=a.checkpoint.read_bytes()
 assert sha256(src.read_bytes()).hexdigest()=='d8fe1582263167519f1e38ce52c588abcf98eea29bd79cc69062d2f98b98ff7b'
 assert sha256(data).hexdigest()=='38960804bf1056f6360c6c4ae12b5371019afd606034fc7c2190bc66b1d9c7ab'
 S=[list(map(int,l.split()))for l in data.splitlines()]
 with tempfile.TemporaryDirectory()as t:
  exe=str(Path(t)/'gram');subprocess.run(['c++','-std=c++17','-O3',str(src),'-o',exe],check=True)
  gm=subprocess.run([exe,'12','1'],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True).stdout
 assert sha256(gm).hexdigest()=='37f527c87cf9e53bd6cb39817b655987be7a11ace9b7273d2c2d9b4e2bc05831'
 ans=[];bads=Counter()
 for n,line in enumerate(gm.decode().splitlines()):
  d,g=line.split();b,h=classify(S[int(d)],g)
  if b:bads[tuple(sorted(b))]+=1
  else:ans.append((n,h))
 print('discarded',bads)
 print('bounds',tuple(map(min,zip(*(h for _,h in ans)))))
 print('no026:',[(n,h)for n,h in ans if not h[-1]])
 assert sum(bads.values())==21 and len(ans)==144 and min(h[4]for _,h in ans)==38
 assert sorted((n,h[2],h[4])for n,h in ans if not h[5])==[(5,1,46),(6,1,46),(28,6,53),(29,6,53),(30,6,53),(31,4,48),(32,4,48),(33,4,48),(108,1,48),(122,1,48),(123,3,47),(125,3,47)]
 assert min(2*h[2]+h[5] for _,h in ans)==2
 print('PASS 165 = 21 discarded + 132 genuine 026 + 12 with genuine 020; all accepted give >=38 genuine 024')
 print('min(unit020+unit026)',min(h[2]+h[5]for _,h in ans),'min(2*unit020+unit026)',min(2*h[2]+h[5]for _,h in ans))
if __name__=='__main__':main()

