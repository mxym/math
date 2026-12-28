"""Rebuild every complete two-panel placement and check the SRG obstruction."""
from pathlib import Path
import os, subprocess, sys, tempfile
here=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory(prefix="conway123-") as tmp:
 t=Path(tmp); hdr=t/"panels.hpp"
 with hdr.open("wb") as f:subprocess.run([sys.executable,"-IB",str(here/"gen_tables.py")],stdout=f,check=True)
 # Only build source in the temp tree, so a stale local quoted header cannot override the generated one.
 cpp=t/"enumerate.cpp";cpp.write_bytes((here/"q.cpp").read_bytes())
 exe=t/"enumerate"
 subprocess.run([os.environ.get("CXX","c++"),"-std=c++17","-O3",str(cpp),"-o",str(exe)],check=True)
 out=t/"boards.out"
 with out.open("wb") as f:r=subprocess.run([str(exe)],stdout=f,stderr=subprocess.PIPE,check=True,text=False)
 line=r.stderr.decode().strip();print(line,flush=True)
 assert line=="DONE 0 178 / 178 stats 9176256 703013 703013 328108 120808 466 3744"
 subprocess.run([sys.executable,"-IB",str(here/"final.py"),str(out)],check=True)
 print("PASS all actual-123 difference roots unique (without genuine 026)")

