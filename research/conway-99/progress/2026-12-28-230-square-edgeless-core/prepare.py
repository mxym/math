from pathlib import Path
import sys,subprocess
base,old,dst=map(Path,sys.argv[1:]);dst.mkdir(exist_ok=True)
subprocess.run([sys.executable,'-IB',str(old/'generate.py'),str(base),'--out',str(dst)],check=True)
f=dst/'board.cpp';s=f.read_text()
for a,b in [('if(ij+jold!=1)return false','if(ij!=jold)return false'),('t.k!=2||t.j!=1','t.k!=2||t.j!=0')]:
 assert s.count(a)==1;s=s.replace(a,b)
f.write_text(s)

