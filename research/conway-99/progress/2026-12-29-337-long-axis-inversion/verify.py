from pathlib import Path
import runpy
module=runpy.run_path(str(Path(__file__).with_name("search.py")))
extend,can=module["extend"],module["can"]
L=[[[0]]]
for n,k in enumerate((4,7,23,7,0),2):
    S={can(T):T for M in L for T in extend(M)}
    assert len(S)==k,(n,len(S),k)
    print(n,len(S))
    L=list(S.values())
print('PASS')
