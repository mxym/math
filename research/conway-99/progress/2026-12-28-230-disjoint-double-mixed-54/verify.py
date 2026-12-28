"""Reuse the frozen 00+doubled complete26 builder without reimplementing its source domain."""
from pathlib import Path
import argparse,hashlib,tempfile,sys,subprocess
ap=argparse.ArgumentParser();ap.add_argument('old00',type=Path);ap.add_argument('old26',type=Path);ap.add_argument('ledger',type=Path);ap.add_argument('b22packet',type=Path);a=ap.parse_args()
args=[p.resolve() for p in (a.old00,a.old26,a.ledger)]
f=(a.b22packet/'verify.py').resolve();assert hashlib.sha256(f.read_bytes()).hexdigest()=='4f1bdb0109f72665c11ce8e0c821c23fff36406d2e23b5f27ad2b14a3dbccc24'
s=f.read_text();i=s.index(" subprocess.run(['c++','-O3','-std=c++17',str(home/'joint.cpp')");j=s.index('with tempfile.TemporaryDirectory() as tmp:',i)
s=s[:i]+""" Path('words').write_text(str(len(word))+' '+' '.join(map(str,word))+'\\n')
 subprocess.run(['c++','-O3','-std=c++17',str(home/'mixed.cpp'),'-o','check'],check=True)
 with open('stream') as fp:u=subprocess.run(['./check'],stdin=fp,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,check=True)
 lines=u.stderr.decode().splitlines();print('\\n'.join(lines[-3:]));assert lines[-3:]==['type 0 256 0 0 0 0 0 256 256 0','type 1 576 0 0 3712 0 0 0 0 0','type 2 324 0 0 0 0 0 13456 324 0']
 print('PASS: mixed pure/b22 double excluded in all 3,712 complete26 options.')
"""+s[j:]
home=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as td:
 tmp=Path(td);(tmp/'verify.py').write_text(s);(tmp/'mixed.cpp').write_bytes((home/'mixed.cpp').read_bytes())
 subprocess.run([sys.executable,'-B',str(tmp/'verify.py'),*map(str,args)],check=True)
