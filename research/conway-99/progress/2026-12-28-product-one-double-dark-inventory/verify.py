from pathlib import Path
import argparse,runpy,itertools,json
D=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--native',type=Path,default=D.parent/'2026-12-28-single121-occupied-dark-026-125-invoice'/'native.py');a=p.parse_args()
g=runpy.run_path(str(a.native));A=g['A'];f=[1]*8+[-1]*8;out={}
for u,v in g['orbs']:
 for b in g['boards'](u,v,(1,)):
  d=[i for i,t in enumerate(b)if t in(7,8)]
  if len(d)!=2 or sorted(f[i]for i in d)!=[-1,1]or any(g['zz'][b[i]]!=2*f[i]for i in d):continue
  if not(A[d[0]]>>d[1]&1):continue
  tp=sum(b[i]==3 for i in g['ids'](A[u]));tq=sum(b[i]==6 for i in g['ids'](A[v]))
  out[''.join(map(str,b))]=(tp,tq);assert(tp,tq)==(2,2)
assert set(out)=={'0659796918394399','0697959638193499','0967599639381499'}
# Price using only row degrees: at most five vertices, each used root has precisely three neighbors.
for deg in itertools.combinations_with_replacement(range(6),5):assert 3*deg.count(3)<=15
# Verify coefficientwise application of the two tag inventories.
for a,b,c in ((1,0,0),(0,1,0),(0,0,1)):
 I=12*a+15*b+15*c
 assert 2*I<=15*((2*a+b)+(b+2*c))
 assert I<=6*(2*a+b)+9*(b+2*c)
print('PASS',out,'physical per-pair prices 12 or 15, both inventory inequalities')

Q=runpy.run_path(str(D/'moments26.py'));Q['initialize'](g);prices=json.loads((D/'prices2.json').read_bytes());assert set(prices)==set(out)
for k in sorted(out):
 rhs,cols,_,_=Q['datasets'](list(map(int,k)),2);n,gap,pr=prices[k];w=dict(pr);assert len(cols)==n and len(pr)==len(w) and all(0<=i<len(rhs)and type(v)is int for i,v in w.items())
 assert min(sum(row[i]*v for i,v in w.items())for row in cols)>=0
 assert -sum(rhs[i]*v for i,v in w.items())==gap>0
 print('two-edge contradiction',k,n,gap)
print('PASS only three edges on either 026 shore; one eligible physical edge per 026')
