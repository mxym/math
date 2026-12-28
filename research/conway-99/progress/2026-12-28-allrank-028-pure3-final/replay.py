"""Replay every emitted integral witness, every priced single sleeve, every double-root and deeper branch."""
from pathlib import Path
import runpy,subprocess,hashlib,lzma,base64,gzip,os,tempfile,argparse,collections,concurrent.futures
D=Path(__file__).resolve().parent
def decode(data):
 p=10;assert data[:p]==b'C99E3FREE\1'
 def u():
  nonlocal p
  v=h=0
  while True:
   x=data[p];p+=1;v+=(x&127)<<h
   if x<128:return v
   h+=7;assert h<=77
 def z():
  x=u();return -(x//2)-1 if x&1 else x//2
 bank=[]
 for _ in range(u()):
  hdr=[u(),u(),u()];ps={}
  for _ in range(u()):
   i=u();c=z();k=int.from_bytes(data[p:p+84],'little');p+=84;assert k>>666==0;w={}
   while k:t=k&-k;w[t.bit_length()-1]=z();k^=t
   assert i not in ps;ps[i]=c,w
  s=[z()for _ in range(u())];more=[[u()for k in range(4)]for _ in range(u())];bank.append([hdr,ps,s,more])
 assert p==len(data)and len(bank)==188;return bank
def check_price(B,W,c,price):
 ix=lambda i,j:i*(i+1)//2+j
 assert 63*c+sum(price.get(ix(i,j),0)*(14-B[i].bit_count()if i==j else 2-(B[i]>>j&1)-(B[i]&B[j]).bit_count())for i in range(36)for j in range(i+1))<0
 for w in W:
  ids=[];h=w
  while h:t=h&-h;ids.append(t.bit_length()-1);h^=t
  assert c+sum(price.get(ix(i,j),0)for k,i in enumerate(ids)for j in ids[:k+1])>0
def call(exe,cmd,raw):
 return subprocess.run([str(exe),cmd],input=raw,text=True,capture_output=True,check=True).stdout.splitlines()
def task(src):
 exe,b,(hd,prices,stats,deep)=src;raw='B '+' '.join(map(str,b))
 q=call(exe,'small',raw+'\n');assert list(map(int,q[0].split()[1:]))==hd and q[-1]=='E';root=hd[0]//3;assert len(q)==hd[1+root]+2
 keep=[];used=set()
 for i,line in enumerate(q[1:-1]):
  a=line.split();assert int(a[1])==i
  if a[0]=='C':assert i not in prices and int(a[2])in(1,2,3);continue
  assert a[0]=='L';B=list(map(int,a[3:39]));W=list(map(int,a[39:]));assert len(B)==36 and len(W)==int(a[2])
  if i in prices:check_price(B,W,*prices[i]);used.add(i)
  else:keep.append(i)
 assert used==set(prices)
 ret=collections.Counter(reps=1,prices=len(prices))
 if not keep:
  assert not stats and not deep;ret['single']+=1;return ret
 wh=['-1','-1'];wh[root]=' '.join(map(str,[len(keep)]+keep))
 q=call(exe,'both',raw+' '+' '.join(wh)+'\n');r=list(map(int,q[-1].split()));assert r==stats and r[6]==len(q)-1==len(deep) and sum(r[10::3])==r[5];ret['42']+=r[5]
 if deep:
  inp=[]
  for u in q[:-1]:
   s=u.split();assert s[0]=='U'and len(s)==43;inp.append('B '+' '.join(s[1:]))
  s=call(exe,'deep','\n'.join(inp)+'\n');out=[list(map(int,h.split()))for h in s]
  assert out==deep and all(a[0]==0 for a in out);ret['deep']+=len(out);ret['deep_nodes']+=sum(a[2]for a in out)
 return ret
def main():
 a=argparse.ArgumentParser();a.add_argument('--jobs',type=int,default=1);a.add_argument('--shard',default='0/1');p=a.parse_args();i,n=map(int,p.shard.split('/'));assert 0<=i<n and 1<=p.jobs<=64
 x=runpy.run_path(str(D/'exchange.py'));raw=gzip.decompress(base64.b64decode((D/'remaining.b64').read_bytes()));assert hashlib.sha256(raw).hexdigest()=='148562838378e48e38ce77d01eb9de54363056b1ec17741071bcb6aaeb5feac3'
 rows=[tuple(map(int,x.split()))for x in raw.splitlines()];reps=x['representatives'](rows);assert len(rows)==348 and len(reps)==188 and hashlib.sha256(x['text'](reps)).hexdigest()=='d9f6257d9fba9daaa4c6c8d2eeaec006f8e74cf8819b7494438e8aaab0c835f9'
 data=lzma.decompress(base64.b64decode(b''.join(t.read_bytes().strip()for t in sorted(D.glob('prices.b64.*')))));assert hashlib.sha256(data).hexdigest()==(D/'sha256.txt').read_text().strip();bank=decode(data)
 with tempfile.TemporaryDirectory()as tmp:
  exe=Path(tmp)/'verify';subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(D/'proof.cpp'),'-o',str(exe)],check=True)
  src=[(exe,r,bb)for k,(r,bb)in enumerate(zip(reps,bank))if k%n==i];ct=collections.Counter()
  with concurrent.futures.ThreadPoolExecutor(max_workers=p.jobs)as pool:
   for z,ret in enumerate(pool.map(task,src),1):
    ct.update(ret)
    if z%25==0:print('closed',z,'of',len(src),flush=True)
  print('PASS:',ct,'shard',i,'of',n,flush=True)
  if n==1:print('All 188 representatives / 348 residuals excluded without any assumption on the rank modulo seven.')
if __name__=='__main__':main()
