from pathlib import Path as P
import json,gzip,base64,hashlib,tempfile,os,shutil,subprocess,sys
D=P(__file__).resolve().parent
def resource(k,spec):
 raw=''.join((D/(k+'-%02d.b64'%i)).read_text().strip()for i in range(spec['parts']))
 b=gzip.decompress(base64.b64decode(raw,validate=True));assert hashlib.sha256(b).hexdigest()==spec['sha256'];return b
with tempfile.TemporaryDirectory()as dd:
 T=P(dd);os.chdir(dd)
 for n in ('checked','emit','rings'):subprocess.run([os.environ.get('CXX','c++'),'-O2','-std=c++17',str(D/(n+'.cpp')),'-o',str(T/n)],check=True)
 sys.path.insert(0,str(D));from finite import runparent
 d=json.loads((D/'manifest.json').read_text())
 for e in d['edges']:
  f='safe5e%d.rows'%e;rows=subprocess.check_output([sys.executable,'-IB',str(D/'parents.py'),str(e)]);P(f).write_bytes(rows);ls=rows.decode().splitlines();assert len(ls)==1356
  k='signed%d'%e;P('baseprice').write_bytes(resource(k,d['streams'][k]));cmd=subprocess.run(['./checked','baseprice',str(e)],input=rows,capture_output=True,check=True)
  print(cmd.stdout.decode(),end='',flush=True);tail=[int(l.split()[1])for l in cmd.stdout.decode().splitlines()if l.startswith('TAIL ')]
  k='tail%d'%e;data=json.loads(resource(k,d['streams'][k]));assert tail==sorted(map(int,data))
  for j in tail:
   rec=data[str(j)];pfx=f+'.rp%d'%j;P(pfx+'.prefix').write_text(rec['prefix']);p=subprocess.run(['./emit','prefix',pfx+'.prefix'],input=ls[j]+'\n',text=True,capture_output=True,check=True)
   P(pfx+'.del').write_text(p.stdout);runparent(e,j,rec)
 print('PASS all declared five-positive ten-word domains; no unverified tail.',flush=True)
