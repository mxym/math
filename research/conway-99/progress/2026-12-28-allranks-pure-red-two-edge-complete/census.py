"""Generate the literal labelled 30-station domain for two-edge pure-red pairs."""
import argparse,hashlib,os,pathlib,subprocess,tempfile
def rep(rows):
 table=[]
 for f in range(2):
  it=iter(range(16,30));p={i:(3*f if i==0 else 3*(1-f)if i==3 else next(it))for i in range(16)};p.update({v:k for k,v in list(p.items())});p=tuple(p[i]for i in range(30));assert all(p[p[i]]==i for i in range(30))
  table.append((p,[[sum(1<<p[8*j+k]for k in range(8)if 8*j+k<30 and x>>k&1)for x in range(256)]for j in range(4)]))
 def mate(b):
  a=b[0]>>22&255;assert a in(53,106);p,(q,r,s,t)=table[a==106];return tuple(q[x&255]|r[x>>8&255]|s[x>>16&255]|t[x>>24&255]for k in p for x in[b[k]])
 S=set(rows);R=[];fixed=0
 for b in sorted(S):
  m=mate(b);assert m in S and mate(m)==b
  if m>=b:R.append(b);fixed+=m==b
 return R,fixed
def data(rows):return ''.join(' '.join(map(str,z))+'\n'for z in rows).encode()
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--also-alternate',action='store_true');ap.add_argument('--out');p=ap.parse_args();here=pathlib.Path(__file__).resolve().parent
 with tempfile.TemporaryDirectory()as tmp:
  def compile(name):
   exe=str(pathlib.Path(tmp)/name);subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(here/(name+'.cpp')),'-o',exe],check=True);return exe
  en=compile('enumerate');raw=subprocess.run([en,'2','solve'],check=True,capture_output=True)
  print(raw.stderr.decode().strip(),flush=True)
  ss=[tuple(map(int,l.split()[1:]))for l in raw.stdout.splitlines()];assert len(ss)==len(set(ss))==106958 and all(len(b)==30 for b in ss)
  if p.also_alternate:
   pre=subprocess.run([en,'2'],check=True,capture_output=True);assert len(pre.stdout.splitlines())==2691
   q=subprocess.run([compile('alternate'),'2','0','1','-1'],input=pre.stdout,capture_output=True,check=True)
   tt=[tuple(map(int,l.split()[1:]))for l in q.stdout.splitlines()];assert len(tt)==len(ss) and set(tt)==set(ss)
  R,fixed=rep(ss);assert fixed==870 and len(R)==53914
  rr=data(R);zz=hashlib.sha256(rr).hexdigest();assert zz=='e8d0e9504706db6b47a35f3080ba3ca5f737ec33715d6104bbd478c978ee09fd'
  print('PASS: all 106958 labelled completions; 870 fixed + 53044 exchanged pairs = 53914 representatives. SHA256:',zz,flush=True)
  if p.out:pathlib.Path(p.out).write_bytes(rr)
if __name__=='__main__':main()
