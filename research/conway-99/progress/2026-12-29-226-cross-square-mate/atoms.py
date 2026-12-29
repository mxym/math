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
print('Z (+,+,0) at neutral norms 28..44:',[get(0,n,(1,1,0))for n in range(28,45,2)])
print('125 negative edge / zero cap:',get(1,25,(-1,-1,0)))
print('R (+,+,-) charge 1 at norms 23..39:',[get(1,n,(1,1,-1))for n in range(23,40,2)])
assert [get(0,n,(1,1,0))for n in range(28,45,2)]==[(3714,3715),(3721,None),(3728,None),(3735,None),(3742,None),(3749,None),(3756,None),(3768,3769),(None,None)]
assert get(1,25,(-1,-1,0))==(3806,None)
assert [get(1,n,(1,1,-1))for n in range(23,40,2)]==[(4024,4025),(4029,None),(4032,None),(4035,None),(4038,None),(4041,None),(4044,None),(4048,4049),(4053,None)]
print('PASS all atlas row lookups; absent end is not charged as zero')
