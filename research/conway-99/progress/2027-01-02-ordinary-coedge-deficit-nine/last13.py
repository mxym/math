"""Check the final t=13 peripheral exception against the unfiltered port rows."""
from pathlib import Path
import sys, inspect
if not __debug__:raise RuntimeError("enable assertions")
prior=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2027-01-02-ordinary-no-uniform-four-edge'
sys.path.insert(0,str(prior))
from port import port
src=inspect.getsource(port)
assert src.count("key=(t,y)")==1
env=port.__globals__.copy()
exec(src.replace("key=(t,y)","key=(t,y,s,c)"),env)
spec={(s,c[1:]) for t,y,s,c in env['port']() if t==13 and y==1}
assert len(spec)==9 and sum(s==11 for s,c in spec)==7
assert {x for x in spec if x[0]!=11}=={(10,(0,1,0,9,0)),(10,(0,0,2,8,0))}
print("PASS t=13, y=1: seven mate obstructions and the two already tested diagrams 5,6.")
