"""Extract compact exact combinations for physical C angle and mixed-vector balance."""
from pathlib import Path
import sys,json
D=Path(__file__).resolve().parent
mode=sys.argv[1]
if mode=='angle':
 p=D/'angle-source.py';s=p.read_text().split('\nfor k in (2,4,6,8,10,14):')[0]
 # Freeze the normalized source rows before each reduction.
 s=s.replace('basis=[]','basis=[]; SRCROWS=[]').replace('for i in range(0,len(rr),120):','SRCROWS.extend(rr)\n for i in range(0,len(rr),120):')
 s+=p.read_text().split("print('initial rank',reduce(), 'target',keep,flush=True)")[1].replace('\nfor k in (2,4,6,8,10,14):','\nfor k in (2,):')
 s+="""
v=[0]*(n+1)
active={j:next((u for u in A if u==A[j]),None)for j in keep}
for j in keep:
 v[K.index(j)]=1 if 0 in A[j][3:] else -1
SRCROWS=[list(map(str,w))for w in SRCROWS]
"""
elif mode=='mixed':
 p=D/'mixed-source.py';s=p.read_text().split('\nfor at in [(0,26)')[0]
 s=s.replace("(2,28),(3,37)","(2,28),(3,35),(3,37)")
 s=s.replace("def phase(w,scale,g):","def phase(w,scale,g,a):").replace("return anti(tuple(v%7 for v in times(g,x)))","y=tuple(v%7 for v in times(g,x)); return (y,1) if a else ((y,0) if y==(0,0) else (anti(y),1 if y==anti(y) else -1))")
 s=s.replace("def N(n,sh,g,h,k):","def dh(k,x,v,r):\n return sum(c*(k-2*j)*x**(k-2*j-1)*(v*r)**j for j,c in enumerate(Z['harmonic_formula'](k)) if k>2*j)\ndef N(n,sh,g,h,k):")
 s=s.replace("z=harm(k,x,v2,2*n)\n   if z:row[a,t,phase(w,scale,g)]+=(1+(a!=0))*z","z=dh(k,x,v2,2*n);phase0,sg=phase(w,scale,g,a)\n   if z and sg:row[a,t,phase0]+=(1+(a!=0))*z*sg")
 s+="""
v=[0 if j[:2]!=(2,32) else (1 if 0 in j[2] else -1)for j in K]
from math import gcd
SRCROWS=[]
for r in O:
 t=[r[k]for k in K];d=gcd(*t)
 if d:SRCROWS.append([str(x//d)for x in t])
assert not red({k:j for k,j in zip(K,v) if j})
"""
else:raise SystemExit()
s+="""
Q0=Q(SRCROWS)
U,k=Q0.transpose().rref()
pivs=[next(j for j in range(len(SRCROWS))if U[i,j])for i in range(k)]
D0=[SRCROWS[j]for j in pivs]
W,r=Q([list(a)+[str(x)]for a,x in zip(zip(*D0),v)]).rref()
assert r==k and all(W[i,j]==(i==j)for i in range(k)for j in range(k))
terms=[(pivs[i],str(W[i,k]),D0[i])for i in range(k)if W[i,k]]
print('GOT',len(SRCROWS),k,len(terms),flush=True)
import json
Path(FO).write_text(json.dumps({'rows':len(SRCROWS),'rank':k,'v':v,'terms':terms},separators=(',',':')))
"""
exec(compile(s,str(p),'exec'),{'__file__':str(p),'PUBLIC':Path(sys.argv[2]).resolve(),'FO':str(Path(sys.argv[3]).resolve())})
