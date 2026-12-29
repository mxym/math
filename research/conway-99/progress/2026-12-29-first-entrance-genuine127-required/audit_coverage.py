"""Independently validate every explicit marked orbit map and all original completed records."""
import subprocess,hashlib,tempfile,runpy,sys,os
from pathlib import Path
H=Path(__file__).resolve().parent;dom=Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as path:
 d=Path(path)
 for n in ('iso','checkslots'):
  subprocess.run([os.getenv('CXX','g++'),'-O3','-std=c++17',str(H/(n+'.cpp')),'-o',str(d/n)],check=True)
 orb=d/'orbits'
 with dom.open('rb')as f,orb.open('wb')as out:subprocess.run([str(d/'iso')],stdin=f,stdout=out,check=True)
 assert hashlib.sha256(orb.read_bytes()).hexdigest()=='5f9be35b983d2e7129b732cf26d8899fcfde8f705e47ff30f3ece929eb8ba545'
 subprocess.run([str(d/'checkslots'),str(dom),str(orb)],check=True)
 pick=d/'picked';runpy.run_path(str(H/'ledger.py'))['audit'](dom,orb,H/'receipts.jsonl',H,False,pick)
 assert pick.read_bytes()==(H/'representatives.zb64').read_bytes()
 runpy.run_path(str(H/'support.py'));print('PASS original receipts, 120181 physical isomorphisms and all 334233 actual orbit tests.')
