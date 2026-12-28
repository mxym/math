#!/usr/bin/env python3
from pathlib import Path
import os,subprocess,sys,tempfile
p=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory(prefix='conway99-five-native-') as t:
 exe=Path(t)/'replay'
 subprocess.run([os.environ.get('CXX','c++'),'-O2','-std=c++17',str(p/'replay.cpp'),'-o',str(exe)],check=True)
 data=subprocess.check_output([sys.executable,'-IB',str(p/'atlas.py')])
 for args in [[],['reverse']]:
  subprocess.run([str(exe),*args],input=data,check=True)

