"""Clean replay; Python 3.10+ and a standard C++17 compiler. No borrowed data."""
import os, pathlib, subprocess, sys, tempfile
here=pathlib.Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    raw=pathlib.Path(tmp)/'pairs.txt'; binary=pathlib.Path(tmp)/'trades'
    subprocess.run([sys.executable,'-I','-B',str(here/'prepare.py'),str(raw)],check=True)
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O2',str(here/'check_five.cpp'),'-o',str(binary)],check=True)
    with raw.open() as f: subprocess.run([binary],stdin=f,check=True)
print('PASS: both pure uniqueness reductions, all complete-mate radius-five exchange charts; radius-six contradiction is analytic.')
