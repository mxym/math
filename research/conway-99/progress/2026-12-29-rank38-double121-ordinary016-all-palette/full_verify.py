"""From scratch. Full mode requires every panel AND every signed restriction priced; --sample is not a proof."""
import argparse,base64,collections,gzip,hashlib,json,os,runpy,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
P=Path(__file__).resolve().parent
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--sample',type=int,default=0);p.add_argument('--jobs',type=int,default=2);p.add_argument('--books',type=Path,default=P);p.add_argument('--working-prices',type=Path,default=None,help='individual JSONs; SAMPLE ONLY');p.add_argument('--domain-only',action='store_true');z=p.parse_args()
 assert 1<=z.jobs<=32 and z.sample>=0 and (not z.working_prices or z.sample)
 root=runpy.run_path(str(P/'rebuild.py'));pkg=root['M1'];base=root['base'];check=runpy.run_path(str(pkg/'sign_verify.py'))['check'];make=runpy.run_path(str(base/'material.py'))['make']
 if not z.domain_only:
  if z.working_prices:prices={f.stem:json.loads(f.read_text())for f in z.working_prices.glob('*.json')}
  else:
   meta=json.loads((z.books/'price-manifest.json').read_text());s=b''.join(base64.b64decode((z.books/v).read_text(),validate=False)for v in meta['shards']);assert hashlib.sha256(s).hexdigest()==meta['gz'];b=gzip.decompress(s);assert hashlib.sha256(b).hexdigest()==meta['json'];prices=json.loads(b)
 with tempfile.TemporaryDirectory()as td:
  t=Path(td);root['go'].__globals__['B']=t;root['go']();root['atlas']();src=(t/'eligible').read_bytes().splitlines(keepends=True);assert len(src)==1022407
  if z.domain_only:print('DOMAIN ONLY: no restricted-product exclusion performed');return
  if z.sample:src=src[:z.sample]
  def run(ex,bb):return subprocess.run([str(t/ex)],input=bb,capture_output=True,check=True).stdout
  def part(i):
   data=src[400*i:400*(i+1)];co=run('stage1',b''.join(data)).splitlines();assert len(co)==len(data);picked=[]
   for a,row in zip(data,co):
    a=a.split();v=row.split();assert len(a)==6 and v[:6]==a and int(v[6])==len(v[7:]);outs=[tuple(map(int,x.split(b':')))for x in v[7:]];assert all(len(k)==2 and 1 in k and min(k)>=0 and max(k)<=3 for k in outs)
    if outs:picked.append(b' '.join(a).decode())
   tail=run('stage2',(''.join(l+'\n' for l in picked)).encode()).decode().splitlines()if picked else [];seen=[];need=0;ct=0
   for row in tail:
    v=row.split()
    if v[0]=='H':assert need==0 and len(v)==8;seen.append(' '.join(v[1:7]));need=int(v[7]);assert need>=0
    else:assert v[0]=='F'and need>0;need-=1;ct+=1
   assert need==0 and seen==picked
   keys,nc,ncol,gap=check(tail,prices,make);assert len(keys)==ct==nc,('UNPRICED',sorted(keys-set(prices)))
   return len(data),len(picked),ct,keys,ncol,gap
  tot=collections.Counter();used=set();min_gap=None
  with ThreadPoolExecutor(z.jobs)as ex:
   for n,co,de,ks,ncol,gap in ex.map(part,range((len(src)+399)//400)):
    tot.update(dict(panels=n,coarse=co,deep=de,columns=ncol));assert used.isdisjoint(ks);used.update(ks)
    if gap is not None:min_gap=min(gap,min_gap)if min_gap is not None else gap
    if tot['panels']%40000==0:print('covered',dict(tot),flush=True)
  if z.sample:print('SAMPLE ONLY',dict(tot),'min gap',min_gap);return
  assert used==set(prices)and tot['panels']==1022407;print('FULL',dict(tot),'min gap',min_gap)
if __name__=='__main__':main()
