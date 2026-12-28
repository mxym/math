from pathlib import Path
from fractions import Fraction as F
import runpy
D=Path(__file__).resolve().parent.parent/'2026-12-28-no026-ordinary-star-148'
runpy.run_path(str(D/'stars.py'))['run']()
assert 99*24//4==594 and 14*99//2==693
# Linear combinations of inequalities in the order (D,g,P,n), followed by RHS.
a=(16,0,-4,-4,0);b=(0,1,0,2,2772);c=(32,0,-F(1,4),-18,0)
assert tuple(F(x,2)+y for x,y in zip(a,b))==(8,1,-2,0,2772)
assert tuple(8*x+72*y for x,y in zip(c,b))==(256,72,-2,0,199584)
print('three unconditional rank-38 prices; sum of local path counts=4P; PASS')
