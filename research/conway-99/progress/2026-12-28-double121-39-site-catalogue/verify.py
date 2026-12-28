"""Rebuild the labelled necessary 39-site census, with no saved tables."""
import hashlib, tempfile, subprocess, os,runpy
from pathlib import Path
H=Path(__file__).resolve().parent
def digest(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for t in iter(lambda:f.read(1<<20),b''):h.update(t)
    return h.hexdigest()
def main():
    with tempfile.TemporaryDirectory() as td:
        d=Path(td)
        for name,argv,src,sha,diag in [
          ('atlas',[],None,'fd37e8ba42f6de552b3646a21cb4adc425056d882730c4248361c3c3e1553567','194481/902 eligible 902 split-boards 9931 preorbit 26710'),
          ('wires',['save'],'atlas','6c00ef49fec46633ad26455eeb5aa81fbdc4b355b017a8c0d1d982f86bc20ca7','8081002 from 8977/9931 split charts'),
          ('gram',['0','100000','save'],'wires','7790282ab7eb0ea0baf7e7ef6a570ec7589038a1f698265c92f01922223aa0eb','6691832/8081002; 1389170 residual on 8563 splits')]:
            e=d/name; subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17',str(H/(name+'.cpp')),'-o',str(e)],check=True)
            out=d/(name+'.txt')
            with open(out,'wb')as f,open(d/(src+'.txt')if src else os.devnull,'rb')as inp:
                res=subprocess.run([str(e),*argv],stdin=inp,stdout=f,stderr=subprocess.PIPE,check=True)
            s=res.stderr.decode();print(s.strip(),flush=True);assert diag in s and digest(out)==sha
        runpy.run_path(str(H/'audit.py'))['check'](d/'wires.txt')
    print('PASS: necessary all-edge 39-site catalogue; the 1,389,170 survivors are not asserted realizable.')
if __name__=='__main__':main()
