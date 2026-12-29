from pathlib import Path
import hashlib,runpy
p=Path(__file__).with_name('original_geometry.py')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='8511a05562e97a9591325028174eee8ce3bdec6fb32922d2b567e4dbcedae891'
g=runpy.run_path(str(p))
A=g['arrays'](20,3);assert len(A)==6
z=[g['test'](a,2,0,3)for a in A]
assert z==[(0,0),(44,0),(1370,0),(1370,0),(44,0),(0,0)]
print('PASS: all 6 arrays, 2828 shore allocations, 0 compatible nonunit L triple-split layouts.')
