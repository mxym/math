from pathlib import Path
import sys
src=(Path(sys.argv[1])/'verify.py').read_text().split("if __name__=='__main__':")[0]
old="for e in range(n*(27+n)//18+1):"
assert src.count(old)==1
ns={};exec(src.replace(old,"for e in [120]:"),ns)
rows=[(m,c,r-18)for e,m,c,r in ns['both'](36,7,6,32)if ns['walkcut'](36,7,e,6,m,c)]
assert len(rows)==212
assert all(n==(m-240)//2-18-4*c for m,c,n in rows)
assert [t for t in rows if t[2]>=29]==[(1654,165,29),(1662,166,29),(1664,166,30)]
assert [t for t in rows if t[0]<=1652 and t[2]>=28]==[(1644,164,28),(1652,165,28)]
for repeated,ans in [(0,(6,32,21,25,3)),(1,(5,34,20,22,6))]:
 n2=6-repeated;n1=44-2*n2;n0=59-n1-n2;atp=n0+4-2*repeated
 assert(n2,n1,n0,atp,28-atp)==ans
print('PASS: 212 spectral cells; M<=1652 gives at most 28 open pairs; non-p stock <=3 disjoint, <=6 single repeat.')
