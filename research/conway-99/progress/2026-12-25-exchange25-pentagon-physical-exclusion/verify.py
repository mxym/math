from pathlib import Path
import os, subprocess, tempfile
P=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory()as d:
 z=Path(d)/'verify'
 subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(P/'verify.cpp'),'-o',str(z)],check=True)
 subprocess.run([str(z)],check=True)
