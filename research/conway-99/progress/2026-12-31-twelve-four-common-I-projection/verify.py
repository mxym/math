"""Exact verification in ordinary Python integers; NumPy/SciPy/SymPy only generate the matrices."""
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from model import enum,extend
from bipartite import solve
def check(M,b,cert):
    gap,y=cert;assert all(type(k)==type(v)==int and 0<=k<len(b) for k,v in y) and len({k for k,v in y})==len(y)
    w=dict(y);demand=sum(int(b[k])*v for k,v in y);upper=0
    M=M.tocsc()
    for j in range(M.shape[1]):
        z=sum(int(M.data[x])*w.get(int(M.indices[x]),0)for x in range(M.indptr[j],M.indptr[j+1]))
        upper+=693*max(0,z)
    assert demand-upper==gap>0
    return gap,len(y)
if __name__=='__main__':
    h=Path(__file__).parent;prices=sum([json.loads((h/f'prices-{j}.json').read_text()) for j in range(5)],[])
    allg=list(enum(5));assert len(allg)==len(prices)==25
    strict=[];nc=0;remain=[]
    for (i,dd,cert),g in zip(prices,allg):
        assert i==len(strict)+len(remain) and tuple(dd)==g
        if cert=='open':remain.append(i);continue
        M,b=extend(g,5);nc+=M.shape[1];value=check(M,b,cert);strict.append(value)
        print(i,M.shape,*value,flush=True)
    assert remain==[1] and len(strict)==24
    R,M,b,A=solve();assert M.shape==(931,3258) and len(R)==102
    # Check that case 1 is exactly a K(2,3), independent of the generator's names.
    E={e for e,d in zip(__import__('itertools').combinations(range(5),2),allg[1]) if d==18}
    left={0,4};assert E=={tuple(sorted((i,j)))for i in left for j in set(range(5))-left}
    val=check(M,b,json.loads((h/'bipartite.json').read_text()));assert val==(291053,615)
    print('K2,3 supplemental',len(R),M.shape,*val)
    strict.append(val);print('END 25/25 diagrams; total columns',nc+M.shape[1],'nonzero terms',sum(x[1] for x in strict),'minimum gap',min(x[0] for x in strict))
