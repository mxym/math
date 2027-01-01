from pathlib import Path
import subprocess, tempfile
src=Path(__file__).with_name('verify.cpp')
with tempfile.TemporaryDirectory() as tmp:
 exe=Path(tmp)/'check'
 subprocess.run(['c++','-std=c++17','-O1',str(src),'-o',str(exe)],check=True)
 for n,m,need in [(9,4,[2,7,0]),(8,5,[2,8,9,0]),(7,6,[2,8,61,61,0])]:
  r=subprocess.run([str(exe),str(n),str(m)],capture_output=True,text=True,check=True)
  print(r.stdout,end='')
  assert [int(x.split()[3].rstrip(',')) for x in r.stdout.splitlines() if x.startswith('n')]==need
print('PASS J≥4/5/6 implies F≤8/7/6.')
