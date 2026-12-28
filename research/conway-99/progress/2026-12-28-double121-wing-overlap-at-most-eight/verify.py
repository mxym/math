"""All unquotiented physical 39-station panels with >=9 repeated ring cells."""
from pathlib import Path
import argparse,collections,os,subprocess,tempfile,hashlib,gzip,math
here=Path(__file__).resolve().parent
def run(A,data):return subprocess.run(list(map(str,A)),input=data,stdout=subprocess.PIPE,check=True).stdout
def cc(where,source,out):subprocess.run([os.environ.get('CXX','g++'),'-std=c++17','-O3',str(where/source),'-o',str(out)],check=True)
def s(row):a=row.split();return (int(a[1])&int(a[2])).bit_count()
def main():
 p=argparse.ArgumentParser();p.add_argument('--archive',type=Path,default=here.parent);p.add_argument('--gram',type=Path);p.add_argument('--reverse',action='store_true');args=p.parse_args()
 with tempfile.TemporaryDirectory() as td:
  z=Path(td)
  if args.gram:
   op=gzip.open if args.gram.suffix=='.gz' else open
   with op(args.gram,'rb') as f:g=b''.join(row for row in f if s(row)>=9)
  else:
   dr=args.archive
   if not(dr/'atlas.cpp').exists():
    t=[x for x in dr.glob('*/verify.py') if '7790282ab7eb0ea0baf7e7ef6a570ec7589038a1f698265c92f01922223aa0eb' in x.read_text()]
    assert t;dr=t[0].parent
   for n in ['atlas','wires','gram']:cc(dr,n+'.cpp',z/n)
   atlas=run([z/'atlas'],b'').splitlines(keepends=True);assert len(atlas)==9931
   high=[row for row in atlas if s(row)>=9];assert collections.Counter(map(s,high))=={9:33,10:34,12:18}
   wires=run([z/'wires','save'],b''.join(high));assert collections.Counter(map(s,wires.splitlines()))=={9:33,12:18}
   g=run([z/'gram','0','100000','save'],wires)
  assert hashlib.sha256(g).hexdigest()=='260b8d6dbc9706023e924323fa2519147aa622678c3525ee768def269b1e0766'
  rows=g.splitlines(keepends=True);assert collections.Counter(map(s,rows))=={9:2124,12:4016}
  if args.reverse:rows.reverse()
  primes=[1009,1013,1019,1021,1031,811,821,823,827,829,839,853,857,859,863,877,881,883,887,907,911]
  assert all(x%j for x in primes for j in range(2,math.isqrt(x)+1)) and math.prod(primes)>28**37
  for n in ['wires.cpp','allcols_long.hpp','polar.cpp','price.cpp','fastprices.hpp']:(z/n).write_bytes((here/n).read_bytes())
  for n in ['price','polar']:cc(z,n+'.cpp',z/n)
  out=run([z/'price','360','2'],b''.join(rows)).splitlines()
  assert len(rows)==len(out);tail=[];counts=collections.Counter()
  for row,o in zip(rows,out):
   a=o.split();assert a[:5]==row.split()[:5]
   if len(a)==7:assert a[-1] in (b'Rnot37',b'EMPTY');counts[s(row),a[-1].decode()]+=1
   else:
    assert len(a)==11 and a[-1] in (b'1',b'0')
    if a[-1]==b'0':assert int(a[-3])>0;counts[s(row),'integer price or missing mandatory group']+=1
    else:tail.append(row)
  print('Phase 1:',sorted(counts.items()),'open',len(tail),flush=True)
  out=run([z/'polar','5000000','21'],b''.join(tail)).splitlines();assert len(out)==len(tail)
  for row,o in zip(tail,out):
   a=o.split();assert a[:5]==row.split()[:5] and (a[-1] in (b'Rnot37',b'EMPTY') or (len(a)==12 and a[-1]==b'0')),o;counts[s(row),'finite/exterior']+=1
  assert sum(counts.values())==6140;print('PASS 6140/6140 unbiased color panels with >=9 common dark cells:',sorted(counts.items()),flush=True)
if __name__=='__main__':main()
