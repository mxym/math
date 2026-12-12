#!/usr/bin/env python3
"""Exact norm-circle radius-10 replay using Python stdlib and GNU C++17."""
import ctypes
import hashlib
import os
from pathlib import Path
import subprocess
import sys

NAME="2026-12-12-sidon12-norm66-binary-trades-v1.cpp"
SHA="a178ad0818065db77948dd0e468cc79eb722c1abd54d340ae6bbc227b0e38d1d"

def invoke(raw):
    obj=os.memfd_create("sidon-object")
    dll=os.memfd_create("sidon-library")
    p=lambda f:f"/proc/self/fd/{f}"
    gcc=lambda name:subprocess.check_output(["g++","-print-file-name="+name],text=True).strip()
    subprocess.run(["g++","-pipe","-fPIC","-O3","-std=c++17","-x","c++","-","-c","-o",p(obj)],
                   input=raw,pass_fds=(obj,),check=True)
    subprocess.run(["ld","-shared",gcc("crtbeginS.o"),p(obj),gcc("libstdc++.so"),gcc("crtendS.o"),"-o",p(dll)],
                   pass_fds=(obj,dll),check=True)
    dylib=ctypes.CDLL(p(dll))
    dylib.run.argtypes=(ctypes.c_int,ctypes.c_int,ctypes.c_int)
    dylib.run.restype=ctypes.c_int
    return dylib.run(9,10,67)

R=[
"GENERATED d=9 anchors=6 pairs=118098",
"NORM66_GENERAL_TRADE_TERMINAL d=9 target=67 anchors=6 pairs=118098 unique=118098 masks=118071 eligible=0 dfs=0 positive=0 hist 1:118044 2:27",
"GENERATED d=10 anchors=20 pairs=6495390",
"NORM66_GENERAL_TRADE_TERMINAL d=10 target=67 anchors=20 pairs=6495390 unique=6495390 masks=6486897 eligible=0 dfs=0 positive=0 hist 1:6478416 2:8469 3:12",
]

def main(argv):
    assert __debug__
    path=Path(argv[0]) if len(argv)>0 else Path(__file__).with_name(NAME)
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==SHA
    if len(argv)>1:
        assert argv[1]=="--internal-native"
        raise SystemExit(invoke(raw))
    t=subprocess.run([sys.executable,"-B","-S",__file__,str(path),"--internal-native"],
                     check=True,stdout=subprocess.PIPE,text=True)
    print(t.stdout,end="")
    assert t.stdout.splitlines()==R
    print("Exact radius-10 exclusion for the fixed 66-point norm-circle plus zero, not a global bound.")

if __name__=="__main__":
    main(sys.argv[1:])
