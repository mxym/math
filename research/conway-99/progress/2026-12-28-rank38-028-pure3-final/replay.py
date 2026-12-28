"""Replay the rank-38 three-edge endpoint. Stdlib Python 3.10+, C++17. Use --jobs N to parallelize."""
from pathlib import Path
import tempfile,json,gzip,lzma,base64,hashlib,subprocess,os,argparse,collections,concurrent.futures
import runpy
_ex=runpy.run_path(str(Path(__file__).resolve().with_name('exchange.py')))
mate,representatives,text=(_ex[k]for k in ('mate','representatives','text'))
unpack=runpy.run_path(str(Path(__file__).resolve().with_name('decode.py')))['unpack']
def sha(b):return hashlib.sha256(text([b])).hexdigest()
def proof_single(exe,b,cert):
 q=subprocess.run([str(exe),'single'],text=True,input='B '+' '.join(map(str,b))+'\n',capture_output=True,check=True)
 lines=q.stdout.splitlines();r,n0,n3=map(int,lines[0].split()[1:]);assert [r,n0,n3]==cert['h'] and lines[-1]=='E'
 n=n0 if r==0 else n3;assert len(lines)==n+2;prices={k:(c,dict(w))for k,c,w in cert['p']};seen=set();direct=0
 for k,l in enumerate(lines[1:-1]):
  a=l.split();assert int(a[1])==k
  if a[0]=='C':assert k not in prices and int(a[2])in (1,2,3);direct+=1;continue
  assert a[0]=='L'and k in prices;B=list(map(int,a[3:39]));masks=list(map(int,a[39:]));assert len(masks)==int(a[2])and len(B)==36
  c,w=prices[k];seen.add(k);idx=lambda i,j:i*(i+1)//2+j
  g=lambda i,j:14-B[i].bit_count()if i==j else 2-(B[i]>>j&1)-(B[i]&B[j]).bit_count()
  assert 63*c+sum(w.get(idx(i,j),0)*g(i,j)for i in range(36)for j in range(i+1))<0
  for v in masks:
   a=[];h=v
   while h:t=h&-h;a.append(t.bit_length()-1);h^=t
   assert c+sum(w.get(idx(i,j),0)for k,i in enumerate(a)for j in a[:k+1])>0
 assert seen==set(prices)and direct+len(prices)==n;return dict(single_boards=1,single_sleeves=n,single_prices=len(prices))
def proof(args):
 exe,ce,b=args;m=ce[0];b=b if ce[1]==0 else mate(b);assert sha(b)==ce[2];a=ce[3]
 if m=='s':return proof_single(exe,b,a)
 if m=='a':
  # Representative 19: source LP retained every one of the 16 sleeves. No whitelist needed.
  assert ce[2]=='bf2640e02ad63c6d2ab1e176661286267a17f70b8ff1cd357fef5c1c48411532'
  v=subprocess.run([str(Path(exe).with_name('real')),'both'],text=True,input='B '+' '.join(map(str,b))+' -1 -1\n',capture_output=True,check=True);z=list(map(int,v.stdout.split()))
  assert z==a and z[6]==0 and all(k<0 for k in z[8::3]) and sum(z[10::3])==z[5]
  return dict(real_double_mothers=1,real_double_42_boards=z[5])
 mode={'h':'hybrid','f':'full'}[m]
 p=subprocess.run([str(exe),mode],text=True,input='B '+' '.join(map(str,b))+'\n',capture_output=True,check=True);z=list(map(int,p.stdout.split()))
 i=9 if m=='h'else 3;assert len(z)>i+2 and z[i+1]==0 and len(z)==i+3+3*z[i+2] and sum(z[i+5::3])==z[i]
 assert z==a,(ce[2],z,a)
 ans={mode+'_mothers':1,mode+'_42_boards':z[i]}
 for k,st,num in zip(z[i+3::3],z[i+4::3],z[i+5::3]):
  if k>=0:ans['local_rank_'+str(k)]=ans.get('local_rank_'+str(k),0)+num
 return ans
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--jobs',type=int,default=1);parser.add_argument('--shard');parser.add_argument('--remaining');p=parser.parse_args()
 assert 1<=p.jobs<=64;d=Path(__file__).resolve().parent
 raw=(Path(p.remaining).read_bytes()if p.remaining else gzip.decompress(base64.b64decode((d/'remaining.b64').read_bytes())))
 assert hashlib.sha256(raw).hexdigest()=='148562838378e48e38ce77d01eb9de54363056b1ec17741071bcb6aaeb5feac3'
 rows=[tuple(map(int,l.split()))for l in raw.splitlines()];R=representatives(rows)
 assert len(rows)==348 and len(R)==188 and hashlib.sha256(text(R)).hexdigest()=='d9f6257d9fba9daaa4c6c8d2eeaec006f8e74cf8819b7494438e8aaab0c835f9'
 certbytes=json.dumps(unpack(lzma.decompress(base64.b64decode(b''.join(q.read_bytes().strip() for q in sorted(d.glob('proof.b64.*')))))),separators=(',',':')).encode()
 assert hashlib.sha256(certbytes).hexdigest()==(d/'certificate.sha256').read_text().strip()
 cs=json.loads(certbytes);assert len(cs)==188
 si,sn=map(int,p.shard.split('/'))if p.shard else (0,1);assert 0<=si<sn
 with tempfile.TemporaryDirectory()as tmp:
  exe=Path(tmp)/'verify';subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(d/'proof.cpp'),'-o',str(exe)],check=True)
  if any(ce[0]=='a' and i%sn==si for i,ce in enumerate(cs)):subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(d/'dualgrid43.cpp'),'-o',str(Path(tmp)/'real')],check=True)
  todo=[(exe,ce,b)for i,(ce,b)in enumerate(zip(cs,R))if i%sn==si];ct=collections.Counter()
  with concurrent.futures.ThreadPoolExecutor(max_workers=p.jobs)as pool:
   for i,x in enumerate(pool.map(proof,todo),1):
    ct.update(x)
    if i%25==0:print('closed',i,'of',len(todo),flush=True)
  print('PASS:',len(todo),'of 188 (shard',si,'/',sn,')',dict(ct),flush=True)
  if sn==1:print('ALL 188 representatives / ALL 348 residuals impossible at rank 38. No physical three-edge pure-red pair exists at rank 38.')
if __name__=='__main__':main()

