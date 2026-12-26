"""Two-site native integrality phase on the fourth no-125 supports. Standard library only."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,sys,gzip,tarfile,json
def main():
 paths=[Path(x)for x in sys.argv[1:]]
 if len(paths)!=8:raise SystemExit('usage: verify.py FOUR-LAYER-DIR no024-dir fourthstrong-dir H0-dir nine-dir six-dir ordinary-full-dir native-colors-dir')
 f=paths.pop(0);src=(f/'verify.py').read_bytes().rstrip(b'\n');assert hashlib.sha256(src).hexdigest()=='6d5d59fc1a5f07840a1deee1f708e39810004bfda15edc7969f6a1ab6ee70f84'
 ns={'__name__':'fourlayer'};exec(compile(src,'pinned-fourlayer','exec'),ns)
 R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q=ns['run'](paths,{})
 banned={'Dfield','Nfield','Edata','LF','saturated'}
 good=eq-banned
 assert len(o)==221
 with tarfile.open(paths[0]/'replay.tar.gz','r:gz')as t:raw=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
 assert raw[150]==[0,'C',[-7,105,1,3]] and raw[59]==[0,'C',[-8,114,1,2]]
 h=ar['G222']-2*L;b=ar['G226'];e=ar['G020']/2;z=ar['G333'];v=ar['G228']
 mat=[o,N,D,L,E,U,g,C,I,Q,h,b,e,z,v,J]
 cs=[-26040582,-297801,45318,89796,-32515,-1014,5022,58310,-32130,-32515,816,1602,3666,384,-1869,385]
 target=7*8316*(R['atom150']-R['atom59'])-sum((c*x for c,x in zip(cs,mat)),0*o)
 # Membership in the exact span of universal equalities: no model inequalities, fixed N or fitted cells.
 def sparse(x):return {i:F(t)for i,t in enumerate(x)if t}
 piv={}
 def reduce(row):
  for j in sorted(piv):
   c=row.get(j,0)
   if not c:continue
   for k,a in piv[j].items():
    t=row.get(k,0)-c*a
    if t:row[k]=t
    elif k in row:del row[k]
  return row
 for k in sorted(good,key=lambda k:(sum(bool(x)for x in K[k]),k)):
  row=reduce(sparse(K[k]))
  if row:
   j=min(row);f=row[j];piv[j]={i:a/f for i,a in row.items()}
 assert not reduce(sparse(target)), 'Original-coordinate equality failed'
 coord=[(-c)%7 for c in cs]
 assert coord==[1,0,0,0,0,6,4,0,0,0,3,1,2,1,0,0],coord
 print('PASS original 221 coordinates,',len(good),'universally valid signed equations, rank',len(piv),'no inequalities or fixed D/N/E/L. Integrality: 1-U+4g+3h+b+2e+z=0 mod 7.')
if __name__=='__main__':main()
