"""Usage: python check.py path/to/Y16-t0/check-t0.py path/to/Y16-t2/check-t2.py"""
from pathlib import Path
import hashlib,sys,json
base_file,price_file=map(Path,sys.argv[1:3])
try: extras=PRICES
except NameError: extras=json.loads(Path(__file__).with_suffix('.prices').read_text())
src=base_file.read_text().split('def confirm_bound')[0]
assert hashlib.sha256(src.encode()).hexdigest()=='3b3877e663850c41d615e4e7c808a33a1095f01a432e5bd338e6040731433921'
s=' for W in range(99,630):'
assert src.count(s)==1
src=src.replace(s,s+'\n  if (W+int(t-F(1,2)))%2!=1:continue')
sys.argv=['check.py','51','3/2']
exec(compile(src,str(base_file),'exec'),globals())
p0,p1,p2,p3=json.loads(''.join(price_file.with_suffix('.prices'+str(i)).read_text().strip()for i in range(4)))
p3+=json.loads(base_file.with_suffix('.extra-prices').read_text());p3+=extras
assert list(map(len,(p0,p1,p2,p3)))==[2,6,3,12] and len(R)==13
fs=[price_one(x)for x in p1]+[capprice(x)for x in p3]+[old(x)for x in p0]
ce=[capedge(x)for x in p2]
zs=[]
for i in (1,3,5,7,9,11):
 n,f=summary(F(i,2));assert n>0 and f==0;zs.append(n)
assert zs==[1420,1336,1243,1166,1075,997]
print('VERIFIED entire no-Fano M51/Y12:',zs,sum(zs))
