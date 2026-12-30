from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys,hashlib
here=Path(__file__).resolve().parent
with TemporaryDirectory() as tmp:
    exe=Path(tmp)/'replay'
    subprocess.run(['c++','-O2','-std=c++17',str(here/'propagate.cpp'),'-o',str(exe)],check=True)
    D=subprocess.run([sys.executable,'-IB',str(here/'domain.py')],check=True,capture_output=True).stdout
    assert len(D.splitlines())==4968
    R=subprocess.run([str(exe)],input=D,check=True,capture_output=True)
    assert not R.stderr.strip()
    assert R.stdout.split()==b'4968 0 3:2302 4:2394 5:272'.split()
    print('3 physical fields on distinct crossing edges: 4968 labelled rows',hashlib.sha256(D).hexdigest())
    print(R.stdout.decode().strip(),'PASS')
