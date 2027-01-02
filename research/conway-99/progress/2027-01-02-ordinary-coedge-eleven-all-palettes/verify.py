"""Zhang, Yongxian. Verify the frozen eleven/twelve-edge fixed-order geometric test."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations_with_replacement
import argparse,subprocess,json,tempfile
D=Path(__file__).resolve().parent
import sys
sys.path.insert(0,str(D))
from orbit23 import checkorbit
H={'gram.cpp':'d8fe1582263167519f1e38ce52c588abcf98eea29bd79cc69062d2f98b98ff7b','input.txt':'38960804bf1056f6360c6c4ae12b5371019afd606034fc7c2190bc66b1d9c7ab','mats.txt':'37f527c87cf9e53bd6cb39817b655987be7a11ace9b7273d2c2d9b4e2bc05831'}
OLD={5,28,7,8,105,112,124,31,108,123}
def checked(name,p):
 b=p.read_bytes();assert sha256(b).hexdigest()==H[name];return b
def front(x,t):
 meta=json.loads((D/'whole-reps.json').read_text());reps=meta['reps'];mp={int(k):v for k,v in meta['maps'].items()};assert len(t.splitlines())==165 and len(reps)==60 and len(set(reps))==60 and set(reps).isdisjoint(mp)and set(reps)|set(mp)==set(range(165));s=[[int(z)for z in r.split()]for r in x.splitlines()]
 def val(line):
  j,g=line.split();G=[[16*(k==l)for k in range(12)]for l in range(12)];gs=iter(bytes(g).decode())
  for k in range(12):
   for l in range(k):G[k][l]=G[l][k]=int(next(gs))
  return s[int(j)],G
 a=list(map(val,t.splitlines()))
 for i,(j,f,v)in mp.items():
  assert j in reps and sorted(f)==sorted(v)==list(range(12));S,G=a[i];B,M=a[j]
  assert all(sum(1<<v[k]for k in range(12)if S[l]>>k&1)==B[f[l]]for l in range(12))
  assert all(G[k][l]==M[f[k]][f[l]]for k in range(12)for l in range(12))
 m={int(k):int(v)for k,v in meta['matches'].items()}
 assert set(m)==set(reps)
 for i,n in m.items():
  S,_=a[i]
  def cnt(U):
   if not U:return 1
   b=min(U);return sum(cnt(U-{b,q})for q in sorted(U-{b})if all(not((y>>b&1)and(y>>q&1))for y in S))
  assert cnt(set(range(12)))==n
 return sorted(set(reps)-OLD),m
def check(raw,i,m,lo,hi):
 rows=raw.splitlines();assert len(rows)==hi-lo
 keys=list(combinations_with_replacement(range(m),2));res=[]
 for j,line in enumerate(rows,lo):
  d,k,a,b,h,z,w=map(int,line.split());assert (d,k,a,b)==(i,j,*keys[j])and h in {*range(12),20,-1}and z>=0 and w>=0;res.append(h)
 return res
def main():
 if not __debug__:raise RuntimeError('assertions required')
 p=argparse.ArgumentParser();p.add_argument('--gram',type=Path,default=D.parent/'2027-01-02-ordinary-twelve-endpoint'/'gram.cpp');p.add_argument('--input',type=Path,default=D.parent/'2027-01-02-ordinary-twelve-endpoint-seventeen'/'input.txt');p.add_argument('--rep',type=int,nargs='*');p.add_argument('--front',action='store_true');p.add_argument('--batch',type=int,default=128);a=p.parse_args();assert a.batch>0
 with tempfile.TemporaryDirectory()as wd:
  w=Path(wd);checked('gram.cpp',a.gram);data=checked('input.txt',a.input);(w/'input.txt').write_bytes(data)
  def comp(p,n):subprocess.run(['c++','-O3','-std=c++17',str(p),'-o',str(w/n)],check=True)
  def run(args,input=None):return subprocess.run(args,cwd=w,input=input,capture_output=True,check=True).stdout
  comp(a.gram,'gen');t=run([w/'gen','12','1'],data);(w/'mats.txt').write_bytes(t);checked('mats.txt',w/'mats.txt')
  ids,m=front(data,t);N=lambda i:m[i]*(m[i]+1)//2
  print('reps beyond published:',len(ids),'unordered pairs',sum(N(i)for i in ids),flush=True)
  assert len(ids)==50 and sum(N(i)for i in ids)==256500
  mp={int(k):v[0]for k,v in json.loads((D/'whole-reps.json').read_text())['maps'].items()}
  earlier=[{7,8,105,112,124},{5,28},{31,108,123}]
  assert [[j for j in range(165)if mp.get(j,j)in b]for b in earlier]==[
   [7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,105,112,119,124,126],
   [5,6,28,29,30],[31,32,33,108,122,123,125]]
  if a.front:return
  if a.rep is not None:assert set(a.rep)<=set(ids);ids=sorted(set(a.rep))
  stock={}
  for file in sorted(D.glob('witness-*.txt')):
   for l in file.read_text().splitlines():
    d,code=l.split();d=int(d);assert d not in stock and len(code)==N(d) and all('A'<=x.upper()<='M'for x in code);stock[d]=code
  assert set(stock)==set(front(data,t)[0])
  comp(D/'picked-all.cpp','core')
  orb=checkorbit(data,t,json.loads((D/'orbit-23.json').read_text()))
  for i in ids:
   if i==23:
    # Only compact labelled transports here; every selected physical matrix is independently re-tested.
    keys=list(combinations_with_replacement(range(m[i]),2))
    for j,h0 in sorted(orb.items()):
     pp=f'23 {j} {h0} 0\n'.encode()
     row=run([w/'core','23',str(j),str(j+1)],pp).split()
     d,k,m0,m1,v,q,r=map(int,row);assert (d,k,m0,m1,v)==(i,j,*keys[j],h0) and q>=0 and r>=0
    print('PASS',i,'3039 checked labels transport onto',len(keys),'pairs',flush=True);continue
   code=stock[i]; keys=list(combinations_with_replacement(range(m[i]),2))
   for lo in range(0,N(i),a.batch):
    hi=min(N(i),lo+a.batch);z=[ord(c.upper())-65 for c in code[lo:hi]];h=[v if v<12 else 20 for v in z]
    pin=''.join(f'{i} {j} {v} {int(code[j].islower())}\n'for j,v in enumerate(h,lo)).encode()
    rows=run([w/'core',str(i),str(lo),str(hi)],pin).splitlines();assert len(rows)==hi-lo
    for j,line in enumerate(rows,lo):
     d,k,m0,m1,v,q,r=map(int,line.split());assert (d,k,m0,m1,v)==(i,j,*keys[j],h[j-lo])and q>=0 and r>=0
   print('PASS',i,N(i),flush=True)
  print('strict count',sum(N(i)for i in ids))
if __name__=='__main__':main()
