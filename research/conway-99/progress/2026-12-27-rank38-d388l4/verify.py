"""Reopen only the 51 Fano residuals of the published 837-column pair tariff."""
from pathlib import Path
import sys,runpy,hashlib
parent=Path(sys.argv.pop(1))
assert hashlib.sha256(parent.read_bytes()).hexdigest()=='bc084128610f6102cf4ba0aa9bd42853bc1cc9859a22abfc207ac6a295330143'
r=runpy.run_path(str(parent))
cost=[-z for z in r['left'][r['Vn']:]]
assert len(cost)==len(r['fsign'])==51
p=[min(cost[i] for i,s in enumerate(r['fsign']) if s==j)for j in (0,1)]
assert p==[10296984816,1411201536]
slack=r['num']-388*12*r['T']
assert slack==10971083616 and p[0]+2*p[1]==13119387888>slack
print('PASS one orthogonal plus two other Fanos costs at least',p[0]+2*p[1],'>',slack)
