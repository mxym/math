"""Specialize the previously published exact, rank-free single-axis computation."""
import os,subprocess
from pathlib import Path
p=Path(__file__).resolve().parent.parent/'2026-12-24-E10-per016-twentyseven'/'cap.cjs'
s=p.read_text();needle='(_,id)=>[id,u.w])),H2'
assert s.count(needle)==1
s=s.replace(needle,'(_,id)=>[id,u.w])).filter(([id,v])=>id===0 || (v&255n)===0n),H2')
s=s[:s.index('if(DISJOINT){if(out.max')]+"""
if(out.max!==21||out.ch[1]!==2960||out.ch[2]!==11132||out.ch[3]!==436)throw Error('physical matching coverage/cap');
console.log('PASS maximum e=11 sum 21; all per-colour caps',out.ch,'spectrum',out.h);
"""
subprocess.run(['node','-e',s],env=dict(os.environ,NO_CACHE='1'),check=True)

