# Eight decompositions per unit native 028, or seven on a wedged shore

Zhang, Yongxian. Assume rank 38 with raw 016 and 026 absent. The number of real decompositions of a fixed sign of any **signed-unit native** norm-28 axis into an unordered pair of genuine 018s is at most **eight**; if either shore contains a three-site path, at most **seven**. Thus the respective true-box caps are 28 and 21. Neither box type nor 337 is assumed absent.

Use the previous [ownership and private-site certificate](https://github.com/mxym/math/commit/870f4807c3978b68cd9184693095b7177d2fc6d7). We use its actual 28-site ownership matrix and all its exact real cell upper prices, with a different matrix bound. Let (X,Y) be the positive- and negative-shore matrices, columns indexed by selected splits and scaled by (1/\sqrt{28}), with the old isometric compression onto alternating components. Let (P=X^TX,Q=Y^TY) be matrices on the **same set of splits**. The old off-diagonal block is (S_{PN}=XY^T). Thus (4\|S_{PN}\|_F^2=4\operatorname{tr}(PQ)=\operatorname{tr}((P+Q)^2)-\|P-Q\|_F^2). The diagonal of (P+Q) is one, its off-diagonal entries are (0,\pm1/7). This gives (2\|S_{PN}\|_F^2\le(n+n(n-1)/49)/2). No independence of shores is used.

For every actual shore profile take the old lower bound (L=((48-4e)n+8\sum\ell_i)/28) from the two height moments, and its exact upper price (Z) on the centered opposite-shore adjacency Frobenius norm squared. The necessary inequality is $L^2\le 2Z V$, where $V$ is the smaller of the previous diagonal-and-parity upper bound for $2\|S_{PN}\|_F^2$ and $(n+n(n-1)/49)/2$. Explicitly, writing $m_2=28+4e+2(l+r)$, the previous bound is $n+n(n-1)/49-[n^2 m_2+\mathbf{1}_{n=9}(392-m_2)]/784$ for the two subfamily sizes used here. All 20 profiles at nine splits contradict this combined inequality, with exact minimum margin (263/49); at eight splits all 14 profiles with a wedge contradict it, minimum (36/49). Any larger family contains a prohibited subset. The verifier checks the immutable Git blob of the preceding 42-price verifier, replays all its prices, then uses its first independently valid price for each profile and regenerates the height bounds for the new subfamily size.

In the native inventory write (J=C_{123}-99, E=693\,\mathrm{atom770}). The unoriented signed-unit, one-double and two-double native counts are respectively (C_{028}/2-6J+E, 6J-2E, E). Retaining the old caps 28/36 on the two nonunit groups yields the **all-native** supply (T_0\le14C_{028}+8E), with a further subtraction of seven per actual unit axis with a wedged shore if desired. This is a supply constraint, not full rank-38 exclusion. Run `python3 -I verify.py /path/to/previous/verify.py`.


## Standard-library replay (save as `verify.py`)

```python
"""Independent additions to the immediately preceding verified ownership model."""
from pathlib import Path
from hashlib import sha1
import sys,runpy
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'2026-12-24-rank38-native-028-nine-splits'/'verify.py'
r=p.read_bytes();assert sha1(b'blob '+str(len(r)).encode()+b'\0'+r).hexdigest()=='4b6b8abe352daf938b3c46a998f35f19b6b15ffd'
old=runpy.run_path(str(p))
F,private,add,axes,allprices=[old[k] for k in ('F','private','add','axes','allprices')]
tabs={}
for n in [9,8]:
 prices=allprices[0]
 tab=[]
 for e in range(6):
  T=private(e);P=add(T,n,140-4*e);Z0=add([(k,k*(k-1)//2)for k in range(6)],71-4*n,140-4*e-n*min(k for k,l in T))
  for l in range(e//2+1):
   for r in range(l,e//2+1):
    if f'{e},{l},{r}' not in prices:continue
    V=l+r
    ell=(16*n-max(a for a,b in P if (140-4*e-a,98-9*e-V-b)in Z0))//2
    Z,A,eq,B,ub=axes(e,l,r)
    k,yy,zz,margin=prices[f'{e},{l},{r}'];k=F(k);y=list(map(F,yy));z=list(map(F,zz))
    assert len(y)==len(eq) and len(z)==len(ub) and min(z)>=0 and k>=0
    for j,(_,u,v)in enumerate(Z):
     assert sum(a*b[j]for a,b in zip(y,A))+sum(a*b[j]for a,b in zip(z,B))>=u-2*k*v
    hp=14-2*e+F(4*l,3);hn=14-2*e+F(4*r,3)
    Zmax=sum(a*b for a,b in zip(y,eq))+sum(a*b for a,b in zip(z,ub))+k*k*hp*hn
    m2=28+4*e+2*V
    Vmax=n+F(n*(n-1),49)-F(n*n*m2+(4*(196-m2) if n==10 else 392-m2 if n==9 else 0),784)
    L=F((48-4*e)*n+8*ell,28)
    assert L>0 and Zmax>=0 and Vmax>=0
    Vmax=(n+F(n*(n-1),49))/2
    gap=L*L-2*Zmax*Vmax
    tab.append((e,l,r,ell,gap))
 
 tabs[n]=tab


assert len(tabs[9])==20 and min(t[-1] for t in tabs[9])==F(263,49)
wedged=[t for t in tabs[8] if t[1]+t[2]>0]
assert len(wedged)==14 and min(t[-1] for t in wedged)==F(36,49)
print('PASS 20 nine-split profiles, 14 eight-split wedge profiles; exact minimum margins', F(263,49),F(36,49))

```
