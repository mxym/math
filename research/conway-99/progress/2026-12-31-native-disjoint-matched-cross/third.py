"""Rule out a disjoint K1 next to a matched pair of intersecting octads."""
from pathlib import Path
from itertools import combinations,product
from ast import literal_eval
import json,hashlib,sys,importlib.util
assert __debug__
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
import verify as ds
D=Path(sys.argv[1]) if len(sys.argv)>1 else base.parent/'2026-12-31-matched-octads-joint-population'
for f,h in [('verify.py','cd71e02d8147b3740d635a944cb5477b380a53356f9e82fd970af282e20a7369'),
            ('unique.json','4a3ddb01868d4f8da4b257963cabf06b5b63442144b01ac01eb7308b8f8f8c48'),
            ('outside.json','d74a98c945790a5cd1ba4c1242b57788b1ddc399620e029fa1918bed2c425e78')]:
    assert hashlib.sha256((D/f).read_bytes()).hexdigest()==h
spec=importlib.util.spec_from_file_location('joint',D/'verify.py')
v=importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
x=v.population()
v.residual(v.external(x))
sig=v.orbit(3670)
M={b:n for b,n in zip(v.K,x) if n}
def candidates():
    # Rows are indexed by the third word; columns by one of the first two.
    R=[tuple(v.relabel(m) for m in r) for r in ds.orbit((195,165,90,60,60,90,165,195))]
    assert len(R)==72
    return {tuple(v.join(a,b) for a,b in zip(left,right))
            for left,right in product(R,repeat=2)
            if all((a^b)&3==0 and v.join(a,b) in sig for a,b in zip(left,right))}
def orbit(u):
    for a in v.group:
        w=[v.move(z,a) for z in u]
        for p in ds.perms:yield tuple(w[k] for k in p)

I=range(22)
def pair(u,i,j):
    if i>j:return pair(u,j,i)
    if j<14:return v.U[i][j]
    if i<14:return 1 if v.at(u[j-14],i) else 8
    a,b=i-14,j-14
    return 22 if a==b else 1 if a//4==b//4 or a%4==b%4 else 8

X=[m|(n<<14) for m,n in product(M,ds.q)]
def flag(*idx):
    goal=sum(1<<i for i in idx)
    return [int((z&goal)==goal) for z in X]
def price(u,pack):
    U=[[pair(u,i,j) for j in I] for i in I]
    H=[[(9*v-44)//7 for v in r] for r in U]
    rows=[([int((z&16383)==m) for z in X],n) for m,n in M.items()]
    rows.extend(([int(z>>14==m) for z in X],n) for m,n in ds.q.items())
    rows.extend((flag(i,j),U[i][j])for i,j in product(range(14),range(14,22)))
    rows+=[([-x for x in r],-b)for r,b in rows]
    for i,j,k in combinations(I,3):
        if i<14<=k and U[i][j]==U[j][k]==U[i][k]==8:
            t=flag(i,j,k)
            rows.extend([(t,4),([-x for x in t],-3)])
    cuts,weights=pack
    for k,d in cuts:
        assert k in I and len(d)==22 and d[k]==0 and all(type(z)==int for z in d)
        b=sum(d[i]*d[j]*(27*H[i][j]+H[k][i]*H[k][j]+18*(U[k][i]+U[k][j])-88)
              for i in I for j in I)
        rows.append(([81*v.at(m,k)*sum(d[i] for i in I if v.at(m,i))**2 for m in X],b))
    a=[0]*len(X);t=0
    for idx,w in weights:
        assert 0<=idx<len(rows) and type(w)==int and w>0
        r,b=rows[idx];a=[h+w*z for h,z in zip(a,r)];t+=w*b
    assert min(a)>=0 and t<0
    return len(weights),-t

if __name__=='__main__':
    assert len(X)==1564
    todo=candidates();assert len(todo)==216
    for key,p in json.loads((base/'pair.json').read_text()).items():
        u=literal_eval(key)
        orb=set(orbit(u))
        assert u in todo and orb<=todo
        todo-=orb
        print('orbit, terms, gap:',len(orb),*price(u,p))
    assert not todo
    print('PASS: no third octad beside a pair sharing two labels')
