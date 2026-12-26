"""Exact raw-shell identity and its saturated integrality cut. Python standard library."""
import gzip,hashlib,io,json,sys,zipfile,math
from fractions import Fraction as F
from pathlib import Path
from functools import reduce
from itertools import zip_longest
z=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(z).hexdigest()=='3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c'
a=zipfile.ZipFile(io.BytesIO(z)).read('atlas.json.gz')
assert hashlib.sha256(a).hexdigest()=='b2e4450fafadbd030fc5f12a4ad6581c8dce5477204debb9063411145fbe81fb'
a=json.loads(gzip.decompress(a))['native']
def half(k):return 2 if len(k)==4 and k[:1] in 'CG' and k[1]=='0' and k[2:]!='00' else 1
B={k:[F(c)/half(k) for c in v] for k,v in a.items()}
keys='_o C028 C123 C222 C339 G014 G016 G018 G121 G222 G123 G020 G333 G226 G228 G026 G125'.split()
co=list(map(F,'207504/7 -24 -52 -203 -16 972/7 2196/49 705/49 100/49 118/7 -4/7 132/49 33/49 47/49 -46/49 17/49 2/49'.split()))
assert all(len(B[k])==138 for k in keys+['C042'])
assert all(sum(B[k][i]*c for k,c in zip(keys,co))==B['C042'][i] for i in range(138))
assert all(B['G125'][i]-16*B['G016'][i]==344*B['U125'][i] for i in range(138))
basis='1 C N I L D g h U e z b v'.split()
def v(**cs):return [F(cs.get(k,0)) for k in basis]
one=v(**{'1':1})
S=[one,v(C=1),v(**{'1':99,'N':1}),v(),v(**{'1':231,'I':1}),v(L=1),v(D=1),v(),v(g=1),v(L=2,h=1),v(**{'1':99,'U':1,'L':14}),v(e=1),v(z=1),v(b=1),v(v=1),v(g=4),v(D=16)]
def compose(fc):return [sum(c*t[i] for c,t in zip(fc,S)) for i in range(len(basis))]
w=[49*c for c in compose(co)]
assert all(t.denominator==1 for t in w)
assert w[basis.index('b')]%49==47
mod=[int(t*25)%49 for t in w];mod[basis.index('b')]=0
assert mod==[21,0,0,0,14,36,35,21,35,17,41,0,26],mod
raw=sorted(k for k in B if len(k)==4 and k[0] in 'CG')
assert len(raw)==29 and all(not any(B[k][:121]) for k in keys+raw)
# Independently solve all 29 shell rows in the exact 17-column basis.
M=[[B[k][j] for k in keys]+[B[k][j] for k in raw] for j in range(121,138)]
for i in range(17):
 t=next(j for j in range(i,17) if M[j][i]);M[i],M[t]=M[t],M[i]
 M[i]=[c/M[i][i] for c in M[i]]
 for j in range(17):
  if j!=i:
   u=M[j][i];M[j]=[x-u*y for x,y in zip(M[j],M[i])]
for j,k in enumerate(raw,17):
 fc=[r[j] for r in M]
 assert all(sum(B[k0][i]*c for k0,c in zip(keys,fc))==B[k][i] for i in range(138))
 den=math.lcm(*(t.denominator for t in compose(fc)));assert den==(49 if k=='C042' else 1),(k,den)
print('PASS rank38: 17 independent raw basis columns on all 138; all 29 scalar shells, only C042/2 has denominator 49 on the fourth no125 faces; unique residue for G226.')
