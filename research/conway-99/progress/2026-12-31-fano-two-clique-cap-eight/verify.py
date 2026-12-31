from pathlib import Path
import os,subprocess,tempfile
d=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as w:
 ex=Path(w)/'cliques';subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17',str(d/'cliques.cpp'),'-o',str(ex)],check=True)
 out=subprocess.check_output([str(ex)],text=True)
 expected=['anchor 1: 1 210 6552 36344 35868 7056 0','anchor -1: 1 210 6552 36344 35868 7056 0','size-eight type: 24 2 12 0 total 7056','size-eight type: 32 12 2 0 total 7056']
 if out.splitlines()!=expected:raise ValueError(out)
 print(out,end='');print('PASS all rank-38 absolute-two families have size at most eight.')
