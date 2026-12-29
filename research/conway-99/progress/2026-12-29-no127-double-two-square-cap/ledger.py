"""Audit all completed incumbent signed pipeline receipts. This does not supplant the standalone full replay."""
import ast, hashlib,re,sys
from pathlib import Path
h=Path(__file__).resolve().parent; d=Path(sys.argv[1]).resolve()
dom=(d/'domain0.txt').read_bytes()
assert hashlib.sha256(dom).hexdigest()=='5f578af4c722de352592de6b69557799b2e6c72feea42b409f8881921272ba29'
lines=dom.splitlines(keepends=True);assert len(lines)==454414
where={q:i for i,q in enumerate(lines)};assert len(where)==len(lines)
allkeys=(d/'allthree.txt').read_bytes().splitlines(keepends=True)
assert all(x in where for x in allkeys) and sorted(map(where.__getitem__,allkeys))==list(map(where.__getitem__,allkeys))
cut=270000
prime={x for x in allkeys if where[x]<cut};assert len(prime)==27751
assert (d/'allthree.log').read_bytes().splitlines()[-1].endswith(b'stage 270000 one-sites 693226 eligible rows 35177658 triple-panels 27751')
jobs=sorted((d/'signed_tri').glob('*.key')); seen=[];results=[[],[],[]]
def check(aa,bb,leg):
 assert set(bb)<=set(aa) and len(bb)==len(set(bb))
 assert leg.read_bytes().splitlines()[-1]==f'total {len(aa)} triple boards {len(bb)}'.encode()
for k in jobs:
 a=k.read_bytes().splitlines(keepends=True);seen.extend(a)
 b=k.with_suffix('.mid').read_bytes().splitlines(keepends=True);check(a,b,k.with_suffix('.lg1'))
 c=k.with_suffix('.end').read_bytes().splitlines(keepends=True);check(b,c,k.with_suffix('.lg2'))
 for ix,v in enumerate((a,b,c)):results[ix].extend(x for x in v if where[x]<cut)
assert seen==allkeys and set(results[0])==prime and not results[2]
s0=[len(r)for r in results];assert s0==[27751,4199,0]
covered=cut; outstanding=[]; register=[];bs=d/'triple_resume'
for start in range(cut,len(lines),5000):
 n=min(5000,len(lines)-start);t=bs/f'{start:06d}'
 if not t.with_suffix('.done').exists():outstanding.append(start);continue
 a=lines[start:start+n];acc=[n]
 for j in range(3):
  b=t.with_suffix('.k'+str(j)).read_bytes().splitlines(keepends=True)
  check(a,b,t.with_suffix('.log'+str(j)));assert list(map(where.__getitem__,b))==sorted(map(where.__getitem__,b))
  results[j].extend(b);acc.append(len(b));a=b
 assert ast.literal_eval(t.with_suffix('.done').read_text())==acc
 register.append((start,*acc));covered+=n
print('verified coverage',covered,'of',len(lines),'per-stage',list(map(len,results)),'remaining blocks',outstanding)
for i,r in enumerate(results):
 assert len(r)==len(set(r)) and r==sorted(r,key=where.__getitem__)
 print('certified stage',i,hashlib.sha256(b''.join(r)).hexdigest())
if not outstanding:
 assert covered==len(lines) and not results[2]; print('all original staged keys were tested; terminal empty')
 if '--record' in sys.argv:
  (h/'counts.tsv').write_text(''.join(' '.join(map(str,x))+'\n' for x in [(0,cut,*s0)]+register))
  (h/'outputs.sha256').write_text(''.join(str(len(r))+' '+hashlib.sha256(b''.join(r)).hexdigest()+'\n'for r in results))
