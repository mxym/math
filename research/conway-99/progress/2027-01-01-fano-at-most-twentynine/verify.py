"""Run the exact local enumerations and integer inequalities; no solver or input tables."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import os,sys
if not __debug__:raise RuntimeError('enable assertions')
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from counts import verify_counts
boards=run([sys.executable,'-IB',str(root/'generate.py')],capture_output=True,check=True).stdout
assert len(boards.splitlines())==206144
with TemporaryDirectory() as tmp:
    exe=str(Path(tmp)/'rows')
    run([os.environ.get('CXX','g++'),'-std=c++17','-O3',str(root/'check.cpp'),'-o',exe],check=True)
    result=run([exe],input=boards,stdout=-1,check=True).stdout.decode().split()
    print(*result,flush=True)
    assert result[:2]==['PASS','206144'] and len(result)==4
verify_counts()

