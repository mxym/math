"""Replay every integer E and T in the six top W layers of M48/Y4,t=1/2.
Uses the pinned v2 high-W verification tree (public commit 069e44ea). It calls only
the OLD shape-independent fs/ce functions, before any actual eight-335 Y8 filter.
Python standard library plus SymPy. No generated certificate, float test or optimizer."""
from pathlib import Path
from fractions import Fraction
import sys,hashlib
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp')
top=p/'conway-root-m48-high-v2-dec24/verify.py'
assert hashlib.sha256(top.read_bytes()).hexdigest()=='5fe28efb66c3bb60c55b6c9ad6f0a5fa1a27816acd14a2991347d66fbb6539d3'
sys.argv=['x','--base',str(p/'conway-Y8-complete-root/verify.py'),'--t0',str(p/'conway-Y16-t0-root/verify.py'),'--t2',str(p/'conway-Y16-t2-root/verify.py'),'--square',str(p/'conway-M49-Y0-final-square-root/verify.py'),'--legacy',str(p/'conway-M50-Y36-32-root/verify.py'),'--ordinary',str(p/'conway-r42-ledger-root/ordinary.log'),'--singleton',str(p/'conway-M48-singleton335-17-root/verify.py'),'--rich',str(p/'conway-r42-high-root/rank42-one-fano-rich.tar.gz'),'--census',str(p/'conway-r42-allM-phase-root/census.py'),'--sg-cache',str(top.with_name('angular.cache')),'--W','520']
l=top.read_text().splitlines();env={'__file__':str(top),'__name__':'audit'}
exec('\n'.join(l[:42]).replace("sys.argv=['x','48','1']","sys.argv=['x','48','1/2']"),env)
O=env['OO'];F=Fraction
assert (O['MM0'],O['YV'])==(48,F(1,2))
b=O['body'];i=b.index('def summary(');s=b[i:b.index('   @lru_cache(None)',i)]
s=s.replace('for W in range(99,630):','for W in SCAN:').replace('bad=[];ok=0','bad=[];nraw=0;ok=0')
s+="""
   top=min(M-1,floor((54*r-rho+164*M+14254-36*W-24*Y-37*t)/84))
   for T in range(lo,T1+1):
    nraw+=1;q0=(M*(M-1)-2*T)%M;extra=max(0,F(M-2*top,M)*q0*(M-q0))
    if any(u(t,W,E,T)>0 for u in ce):continue
    if any(u(t,W,E,T)+extra>0 for u in fs):continue
    bad.append((E,T))
  print('FULL',W,ok,nraw,len(bad),flush=True)
  assert ok=={604:73,606:59,608:46,610:33,612:20,614:7}[W] and not bad
"""
O['SCAN']=range(604,615,2);exec(s,O);O['summary'](F(1,2));print('VERIFIED six M48/Y4 layers',flush=True)
