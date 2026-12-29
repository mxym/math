from pathlib import Path
import sys,runpy,tarfile,gzip,json,hashlib
p=Path(__file__).resolve().parent.parent
station=Path(sys.argv[1])if len(sys.argv)>1 else p/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
flags=Path(sys.argv[2])if len(sys.argv)>2 else p/'2026-12-29-no026-complete337flags'/'flags.py'
assert hashlib.sha256(station.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
canonical=runpy.run_path(str(flags))['canonical']
with tarfile.open(station,'r:gz')as t:at=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
ids={(ty,k,tuple(z)):i for i,r in enumerate(at)if isinstance(r,list)for ty,k,z in (r,)}
E={(0,1),(1,2),(0,2)}
def get(q,n,v):
 z=tuple(canonical(q,n,E,v))
 return tuple(ids.get(('T3',k,z))for k in 'WC')
for s in range(14,25):
 print(s,'V',get(2,80-2*s,(-2,1,0)),get(2,80-2*s,(-2,0,0)),'H',get(3,83-2*s,(1,0,-1)),get(3,83-2*s,(1,-1,-1)))
want=[(None,None),(3760,3761),(3752,None),(3745,None),(3738,None),(3731,None),(3724,None),(3718,None),(3706,3707),(3700,None),(3697,None)]
want2=[(None,None),(3950,3951),(3947,None),(3944,None),(3941,None),(3938,None),(3935,None),(3932,None),(3925,3926),(3914,None),(3907,None)]
for s in range(14,25):
 assert get(2,80-2*s,(-2,1,0))==get(3,83-2*s,(1,0,-1))==want[s-14]
 assert get(2,80-2*s,(-2,0,0))==get(3,83-2*s,(1,-1,-1))==want2[s-14]
print('PASS all 44 original W/C flag lookups, both translated descriptions identical')
