from pathlib import Path
from itertools import combinations
from hashlib import sha256
import argparse,subprocess,tempfile
from collections import Counter
BASE=Path(__file__).resolve().parent
GRAM='d8fe1582263167519f1e38ce52c588abcf98eea29bd79cc69062d2f98b98ff7b'
DATA='38960804bf1056f6360c6c4ae12b5371019afd606034fc7c2190bc66b1d9c7ab'
TABLE='37f527c87cf9e53bd6cb39817b655987be7a11ace9b7273d2c2d9b4e2bc05831'
ISO=[(32,31,[0,1,3,2,4,5,7,6,8,10,9,11],[0,1,3,2,5,4,6,7,9,8,10,11]),(33,31,[0,3,1,2,4,7,5,6,10,8,9,11],[0,3,1,2,5,6,4,9,7,8,10,11]),(122,108,[0,1,3,2,4,6,5,7,8,9,11,10],[0,1,2,4,3,5,6,8,7,10,9,11]),(125,123,[0,1,3,2,4,6,5,7,8,9,11,10],[0,1,2,4,3,5,6,8,7,10,9,11])]
def triple(s,g):
 m=[[0]*12 for _ in range(12)];it=iter(map(int,g.decode()))
 for i in range(12):
  m[i][i]=16
  for j in range(i):m[i][j]=m[j][i]=next(it)
 return s,m
def checkiso(data,table):
 shapes=[list(map(int,l.split()))for l in data.splitlines()];raw=[l.split()for l in table.splitlines()]
 assert len(raw)==165
 for i,j,f,t in ISO:
  assert sorted(f)==sorted(t)==list(range(12))
  s,a=triple(shapes[int(raw[i][0])],raw[i][1]);b,g=triple(shapes[int(raw[j][0])],raw[j][1])
  assert all(sum(1<<t[k]for k in range(12)if mask>>k&1)==b[f[l]] for l,mask in enumerate(s))
  assert all(a[l][k]==g[f[l]][f[k]]for k in range(12)for l in range(12))
def checkrow(d,vals):
 n={31:102,108:118,123:118}[d];l=list(combinations(range(n),2));keys=[(i,j)for i in range(n)for j in range(i,n)]
 assert len(vals)==len(keys)
 for expected,((a,b),rr)in enumerate(zip(keys,vals)):
  who,k,i,j,res,vis,checks=map(int,rr.split())
  if not(who==d and k==expected and i==a and j==b and res in set(range(12))|{20} and vis>=0 and checks>=0):raise AssertionError((expected,rr))
 return len(vals)
if __name__=='__main__':
 if not __debug__:raise RuntimeError('use normal mode with assertions enabled')
 ap=argparse.ArgumentParser();ap.add_argument('--gram',type=Path,default=BASE.parent/'2027-01-02-ordinary-twelve-endpoint'/'gram.cpp');ap.add_argument('--input',type=Path,default=BASE.parent/'2027-01-02-ordinary-twelve-endpoint-seventeen'/'input.txt');args=ap.parse_args();data=args.input.read_bytes()
 assert sha256(data).hexdigest()==DATA and sha256(args.gram.read_bytes()).hexdigest()==GRAM
 with tempfile.TemporaryDirectory()as td:
  w=Path(td);g=w/'pinned';exe=w/'seven'
  subprocess.run(['c++','-std=c++17','-O3',str(args.gram),'-o',str(g)],check=True)
  t=subprocess.run([str(g),'12','1'],input=data,capture_output=True,check=True).stdout;assert sha256(t).hexdigest()==TABLE
  checkiso(data,t)
  (w/'input.txt').write_bytes(data);(w/'mats.txt').write_bytes(t)
  subprocess.run(['c++','-std=c++17','-O3',str(BASE/'seven.cpp'),'-o',str(exe)],check=True)
  ans=0
  for d in (31,108,123):
   out=subprocess.run([str(exe),str(d)],cwd=w,capture_output=True,check=True)
   nr=checkrow(d,out.stdout.splitlines());ans+=nr;print('PASS',d,nr,flush=True)
  assert ans==19295
  print('PASS: all seven no026 records, 19,295 matching pairs')

