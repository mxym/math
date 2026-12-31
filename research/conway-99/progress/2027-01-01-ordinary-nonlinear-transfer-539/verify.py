"""Run with python3 -IBu verify.py. Standard library and a C++17 compiler."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from math import comb
import os
if not __debug__:raise RuntimeError("enable assertions")
HERE=Path(__file__).resolve().parent
TARGET={(4,0):-25392629109,(3,0):-24127132599,(4,1):-25338847477,(3,1):-24070514464}

def total(arr,empty):
    # Fix one empty station in advance when at least one is known.
    # Record parity count clipped at nine and total modulo 16.
    states={(empty,0):0}
    for _ in range(99-empty):
        nxt={}
        for (ev,rem),val in states.items():
            for m in range(1-empty,24):
                if arr[m]>=10**15:continue
                key=(min(9,ev+int(m%2==0)),(rem+m)%16)
                alt=val+arr[m]
                if key not in nxt or alt<nxt[key]:nxt[key]=alt
        states=nxt
    return states[9,0]

def main():
    with TemporaryDirectory() as directory:
        out=Path(directory);compiler=os.environ.get('CXX','c++')
        for fname in ('tip','tariff'):
            run([compiler,'-O3','-std=c++17',str(HERE/(fname+'.cpp')),'-o',str(out/fname)],check=True)
        lines=run([str(out/'tip')],stdout=-1,check=True).stdout
        table={tuple(v[:4]):v[-1] for v in (list(map(int,line.split()))for line in lines.splitlines())}
        assert len(table)==len(lines.splitlines())==2523
        assert [table.get((12,5,23,s)) for s in range(31,37)]==[None,None,None,143,135,129]
        print('tip table',len(table),flush=True)
        charges=run([str(out/'tariff')],input=lines,stdout=-1,check=True).stdout
        results={}
        for line in charges.splitlines():
            g,empty,*v=map(int,line.split())
            assert len(v)==24 and not v[0] and (g,empty) not in results
            results[g,empty]=total(v,empty)
            print(g,empty,results[g,empty],flush=True)
        assert results==TARGET
    general,strict=[2354099+(min(results[g,0],results[g,1])+39999)//40000 for g in (4,3)]
    assert (general,strict)==(1719284,1750921)
    A=min(292*comb(f,2)-18600*f for f in range(9))
    assert general+A>52*30223
    B=min(292*(comb(f,2)-min(comb(f,2),5*f//2 if f<=30 else 46 if f==31 else 32))-18600*f for f in range(33))
    assert B==-459712 and strict+B>538*2399 and general+B+964>525*2399
    print('PASS: N>=53 if T=0; T>=539 if N=0; T+13N>=526.')
if __name__=='__main__':main()

