"""End-to-end cold replay. Temporary compiler outputs only."""
from pathlib import Path
import hashlib,os,runpy,subprocess,sys,tempfile
P=Path(__file__).resolve().parent
source=Path(sys.argv[1])if len(sys.argv)==2 else P.parent/'2026-12-31-three-fano-native-seventeen'/'verify.py'
assert hashlib.sha256(source.read_bytes()).hexdigest()=='2e0a9712be242f3e68ff95e37b008bce9dbd96adc80e0a86a76dea19df6fa059'
env=runpy.run_path(str(source));v=env['vals'](17,1);assert len(v)==517 and all((2*s).denominator==1 for s in v)
h=f'{len(v)} '+ ' '.join(str(int(2*s)) for s in sorted(v))+'\n'
with tempfile.TemporaryDirectory() as tmp:
 D=Path(tmp);cc=os.getenv('CXX','c++')
 for name in ('catalog','connected'):
  subprocess.run([cc,'-O2','-std=c++17',str(P/(name+'.cpp')),'-o',str(D/name)],check=True)
 a=subprocess.run([D/'catalog'],capture_output=True,text=True,check=True)
 assert a.stderr.strip()=='decompositions 27046 normalized forms 64170 classes 25' and len(set(a.stdout.splitlines()))==25
 print(a.stderr.strip(),flush=True)
 z=subprocess.run([D/'connected'],input=h+a.stdout,capture_output=True,text=True,check=True)
 assert z.stdout.splitlines()[-1]=='PASS connected: 650475 raw, 330050 necessary, 4081 single, 20 ordered pair, max 2'
 print(z.stdout,end='',flush=True)
subprocess.run([sys.executable,'-IB',str(P/'split.py'),str(source)],check=True)
print('PASS connected and split: J=17 impossible when F>=3')
