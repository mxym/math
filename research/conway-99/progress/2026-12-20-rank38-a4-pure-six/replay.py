import subprocess,sys
from pathlib import Path
ids=(1820,938,987,1330,1828,2129);expected=(9,1303,7140,10929,8486,83871)
for f,s in zip(ids,expected):
 p=subprocess.run(['./purecheck','200000','1'],input=Path(f'global4-{f}.in').read_bytes(),stdout=subprocess.PIPE,check=True).stdout.decode();q=next(x for x in p.splitlines()if x.startswith('GLOBAL')).split();assert q[2:6]==['0','0','FRONT','0'],p;print(f, 'empty; nodes',q[1]);assert int(q[1])==s
print('No conclusion here about the 2164 profile or the mixed directions.')
