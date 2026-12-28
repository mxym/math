"""Full 39-site real-rank-36 exclusion, based on the previously frozen rank<=35 catalogue."""
import argparse,base64,gzip,hashlib,json,lzma,os,runpy,shutil,subprocess,sys
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter
H=Path(__file__).resolve().parent
def main():
    p=argparse.ArgumentParser();p.add_argument('--base',type=Path,default=H.parent/'2026-12-28-double121-real-rank-at-least-36');a=p.parse_args();base=a.base.resolve()
    old=runpy.run_path(str(base/'verify.py'));run=old['run'];sha=old['sha'];make=runpy.run_path(str(base/'material.py'))['make'];treecheck=runpy.run_path(str(H/'exact.py'))['treecheck']
    b64=b''.join(p.read_bytes().strip()for p in sorted(H.glob('trees*.b64')));raw=lzma.decompress(base64.b64decode(b64,validate=True));assert hashlib.sha256(raw).hexdigest()==(H/'trees.sha256').read_text().strip();tree=json.loads(raw)
    with TemporaryDirectory()as td:
        t=Path(td)
        for nm in ('atlas','wires','canon','screen','rights','allcols'):
            subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17',str(base/(nm+'.cpp')),'-o',str(t/nm)],check=True)
        code=(base/'rights.cpp').read_text();head,mark,_=code.partition('int main(int ac,');assert mark;(t/'panel.hpp').write_text(head)
        # Compile only beside the generated literal panel definition so no installed include wins.
        shutil.copyfile(H/'prop.hpp',t/'prop.hpp');shutil.copyfile(H/'prop.cpp',t/'prop.cpp');subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17','-I',str(base),str(t/'prop.cpp'),'-o',str(t/'prop')],check=True)
        run([t/'atlas'],t/'a');run([t/'wires','save'],t/'w',t/'a');run([t/'canon','save'],t/'c',t/'w')
        assert sha(t/'a')=='fd37e8ba42f6de552b3646a21cb4adc425056d882730c4248361c3c3e1553567' and sha(t/'w')=='6c00ef49fec46633ad26455eeb5aa81fbdc4b355b017a8c0d1d982f86bc20ca7'
        run([t/'screen'],t/'m',t/'c');runpy.run_path(str(base/'rnk.py'))['sift'](t/'m',t/'l');run([t/'rights','save'],t/'r',t/'l')
        data=[list(map(int,s.split()))for s in (t/'r').read_text().splitlines()];selected=[v[:7]for v in data if v[6]==7 and v[7]==3]
        assert Counter(v[7]for v in data if v[6]==7)=={1:2799,2:204,3:3176};(t/'chosen').write_text(''.join(' '.join(map(str,v))+'\n'for v in selected))
        run([t/'allcols'],t/'cols',t/'chosen');run([t/'prop',t/'cols'],t/'out',t/'chosen')
        results=[list(map(int,s.split()))for s in (t/'out').read_text().splitlines()];assert len(results)==3176 and Counter(v[0]for v in results)=={0:2446,1:714,2:16};remain={i for i,v in enumerate(results)if v[0]==2};assert set(tree)==set(map(str,remain))
        stats=Counter();nc=0
        with (t/'cols').open()as f:
            for i,s in enumerate(f):
                nc+=1
                if i not in remain:continue
                n,*cc=map(int,s.split());assert n==len(set(cc))==len(cc);v=selected[i];ss=treecheck(make(*v[1:5]),cc,tree.pop(str(i)));print('tail',i,ss,flush=True);stats.update(ss)
        assert nc==len(results) and not tree;print('PASS: all 6179 real-rank-36 candidate panels eliminated (3003 original Hall, 2446 exact local propagation, 714 exact integer duals, 16 exhaustive outside-mask certificates).',dict(stats),flush=True)
if __name__=='__main__':main()
