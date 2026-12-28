"""Exhaustive necessary shape and exterior dual proof for the six-grid theorem."""
from pathlib import Path
import runpy,itertools,collections,hashlib,subprocess,tempfile,os,argparse,shutil,json
H=Path(__file__).resolve().parent
def literal(make,t):
    _,u,v,x,y,_,b,*w=t;n=39+2*b;a=make(u,v,x,y)+[0]*len(w)
    assert len(w)==2*b
    for i,m in enumerate(w):
        a[39+i]=m|(1<<(39+(i^1)))
        for j in range(39):
            if m>>j&1:a[j]|=1<<(39+i)
    assert all((a[i]>>j&1)==(a[j]>>i&1)and(i!=j or a[i]>>j&1==0)for i in range(n)for j in range(n))
    assert all((a[i]&a[j]).bit_count()<=2-(a[i]>>j&1)for i in range(n)for j in range(i))
    return a
def dual(a,masks,y):
    n=len(a);pp=[(i,j)for i in range(n)for j in range(i)if 2-(a[i]>>j&1)-(a[i]&a[j]).bit_count()>0];pr={p:n+1+i for i,p in enumerate(pp)}
    b=[99-n]+[14-v.bit_count()for v in a]+[2-(a[i]>>j&1)-(a[i]&a[j]).bit_count()for i,j in pp];yy=[0]*len(b);assert len(dict(y))==len(y)
    for i,q in y:assert type(i)is int and 0<=i<len(b)and type(q)is int;yy[i]=q
    cost=-sum(q*v for q,v in zip(yy,b));assert cost>0
    for m in masks:
        p=[i for i in range(n)if m>>i&1];assert yy[0]+sum(yy[i+1]for i in p)+sum(yy[pr[j,i]]for i,j in itertools.combinations(p,2))>=0
    return cost
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--base',type=Path,default=H.parent/'2026-12-28-double121-real-rank-at-least-36');ap.add_argument('--projector',type=Path,default=H.parent/'2026-12-28-double121-real-rank-exactly-37');arg=ap.parse_args();base=arg.base.resolve();proj=arg.projector.resolve()
    X=runpy.run_path(str(base/'verify.py'));run,sha=X['run'],X['sha'];make=runpy.run_path(str(base/'material.py'))['make'];P=runpy.run_path(str(proj/'exact.py'))['projector']
    with tempfile.TemporaryDirectory()as dir:
        t=Path(dir);cxx=os.environ.get('CXX','g++')
        for nm in ('atlas','wires','canon'):
            subprocess.run([cxx,'-O3','-std=c++17',str(base/(nm+'.cpp')),'-o',str(t/nm)],check=True)
        code=(base/'rights.cpp').read_text();head,mark,_=code.partition('int main(int ac,');assert mark;(t/'panel_6.inc').write_text(head)
        for nm in ('proj.hpp','xcols.hpp','active.cpp','prism.cpp','gridclose.cpp','gridext.cpp'):shutil.copyfile(H/nm,t/nm)
        for nm in ('active','prism','gridclose','gridext'):
            subprocess.run([cxx,'-O3','-std=c++17','-I',str(base),str(t/(nm+'.cpp')),'-o',str(t/nm)],check=True)
        run([t/'atlas'],t/'a');run([t/'wires','save'],t/'w',t/'a');run([t/'canon','save'],t/'c',t/'w')
        assert sha(t/'a')=='fd37e8ba42f6de552b3646a21cb4adc425056d882730c4248361c3c3e1553567'and sha(t/'w')=='6c00ef49fec46633ad26455eeb5aa81fbdc4b355b017a8c0d1d982f86bc20ca7'
        run([t/'active'],t/'active.dat',t/'c');run([t/'prism'],t/'high',t/'active.dat')
        n=0
        with (t/'high').open()as fi,(t/'six').open('w')as fo:
            for l in fi:
                if l.split()[6]=='6':fo.write(l);n+=1
        assert n==52583
        run([t/'gridclose','all'],t/'extend',t/'six');run([t/'gridext'],t/'right',t/'extend')
        ts=(t/'extend').read_text().splitlines();q=(t/'right').read_text().splitlines();assert len(ts)==len(q)==1848
        op=[];ct=collections.Counter()
        for l,d in zip(ts,q):
            a=list(map(int,l.split()));b=list(map(int,d.split()));assert b[:7]==a[:7];ct[b[7],b[8]]+=1
            if b[8]==2:op.append(a)
        assert ct=={(37,0):135,(36,2):3,(36,1):38,(38,0):1668,(36,0):4};assert len(op)==3
        (t/'last').write_text(''.join(' '.join(map(str,ss))+'\n'for ss in op));run([t/'gridext','columns'],t/'cols',t/'last');cc=(t/'cols').read_text().splitlines();p=json.loads((H/'prices.json').read_text());assert len(p)==len(cc)==3
        for i,(s,l,pr)in enumerate(zip(op,cc,p)):
            n,*m=map(int,l.split());assert n==len(m)==len(set(m));a=literal(make,s);k,_=P(a,False);v,_=P(a,True);res=[x for x in m if k(x)[0]>=0 and v(x)[0]>=0];assert (n,len(res))==[(1428,396),(720,206),(720,240)][i];print('strict exterior price',i,n,len(res),dual(a,res,pr),flush=True)
        print('PASS: 52583 six-rectangle panel representatives -> 1848 full six-grid extensions -> 3 panels with every compulsory row -> zero exact exterior completions.',flush=True)
if __name__=='__main__':main()
