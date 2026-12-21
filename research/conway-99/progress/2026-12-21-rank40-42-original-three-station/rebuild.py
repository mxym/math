"""Reconstruct the two public chart adaptations. Run from a clean writeable location."""
from pathlib import Path
import json,gzip,sys,subprocess
from flint import fmpq_mat as M
atlas=Path(sys.argv[1]).resolve();graph=Path(sys.argv[2]).resolve();out=Path(sys.argv[3]).resolve();rr=int(sys.argv[4]);p={40:50,42:8}[rr]
out.mkdir(parents=True,exist_ok=True);(out/'user').symlink_to(graph,target_is_directory=True) if not (out/'user').exists() else None
sys.path.insert(0,str(graph/'unpublished-neighbor-sieve/shared-norm-18'))
from original_site_populations import calc
from rank36_three_types import UNIT
o,w,c,g,u,ub,red=calc(rr,[],export=True);O={str(k):list(map(str,red(x)))for k,x in ub.items()};N={'_o':list(map(str,red(o)))}
for k in sorted(set(UNIT)|{(0,14),(1,23),(2,22),(3,33),(3,35),(3,39),(4,44),(0,28),(0,42),(1,21),(2,34)}):
 ky='%d%02d'%k
 for pre,fc in [('W',w),('G',g)]:N[pre+ky]=list(map(str,red(fc(k))))
 if (9*k[1]-11*k[0]**2)%7==0:N['C'+ky]=list(map(str,red(c(k))))
 if k in u:N['U'+ky]=list(map(str,red(u[k])))
orig=json.loads((atlas/'stable38.json').read_text());res=dict(O);res.update(N);basis=orig['basis'];mb=M([res[s]for s in basis])
if mb.rank()!=21:
 bb=[]
 for key in list(basis)+list(res):
  if key not in bb and M([res[t]for t in bb+[key]]).rank()>len(bb):bb.append(key)
  if len(bb)==21:break
 basis=bb;mb=M([res[s]for s in basis]);assert mb.rank()==21
ii=mb.inv(); vv={s:list(map(str,(M([v])*ii).tolist()[0]))for s,v in res.items()}
(out/'stable38.json').write_text(json.dumps(dict(basis=basis,v=vv,i=list(O),unit=orig['unit'])))
for name in ['pair.py','unitchart.py','tri.py','lp.py','elim.py','global-tripcounts.py','reduce-global-trip.py','rank38-transfer-elim.py']:
 S=(atlas/name).read_text()
 if name in ['pair.py','tri.py']:S=S.replace('fourier(38,','fourier(%d,'%rr).replace("'W',344","'W',%d"%p).replace("'C',-343","'C',%d"%(1-p))
 if name=='elim.py':
  S=S.replace("eq.append(('known original norm14=0',{stable['basis'].index('C014'):Q(1)}))","")
  S=S.replace('3*344','3*%d'%p).replace('-2*344','-2*%d'%p).replace('-9*344','-9*%d'%p).replace('4972*344','4972*%d'%p)
  if rr==42:S=S.replace("freq=collections.Counter","""from ast import literal_eval
for tag,row in list(ie):
 if tag.startswith("('comp',") or tag.startswith("('triWminusC',") or tag.startswith("compat("):eq.append((tag,row))
freq=collections.Counter""")
 if name=='rank38-transfer-elim.py':S=S.replace('V[b[j]]','V['+repr(orig['basis'])+'[j]]')
 if name=='reduce-global-trip.py':S=S.replace('assert len(piv)==31 and len(free)==149 and free[-1]==K-1','assert len(free)+len(piv)==K and free[-1]==K-1')
 (out/name).write_text(S)
(out/'joint135040-tr.json.gz').symlink_to(atlas/'joint135040-tr.json.gz') if not (out/'joint135040-tr.json.gz').exists() else None
for argv in [['pair.py','01','harm'],['unitchart.py','pair-01-harm.json.gz'],['tri.py','unit-pair-01-harm.json.gz','0123','harm'],['elim.py','tri0123-h-unit-pair-01-harm.json.gz'],['global-tripcounts.py'],['reduce-global-trip.py'],['rank38-transfer-elim.py']]:
 subprocess.run([sys.executable,*argv],cwd=out,check=True)
p0=json.load(gzip.open(out/'tri0123-h-unit-pair-01-harm.json.gz'))['basis'];assert p0[21:]==json.load(gzip.open(atlas/'atom-index.json.gz'))['raw'][21:]
source=json.load(gzip.open(out/'rank38-135040-transfer-reduced.json.gz'));target=json.load(gzip.open(Path(__file__).resolve().with_name('rank%d.json.gz'%rr)))
assert source==target
print('matched all reduced inequalities, physical forms and conditional rows, rank',rr)
