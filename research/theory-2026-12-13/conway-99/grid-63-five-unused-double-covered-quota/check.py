from floorF import idx,N,C,rhs,ub,eq,Path,json,Counter,tests,domain
if not __debug__:raise RuntimeError('enable assertions')
_,data=json.loads(Path('proof.json').read_text())
assert len(eq)==len(set(eq)) and not set(eq)&set(ub)
print('rows, basic equalities, upper, columns',len(idx),len(domain(None,None)),len(ub),len(C))
out=json.loads(Path('caps.json').read_text())
assert len(out)==len(tests)==6
s=10**9
for terms,(k,t,e,n,q)in zip(out,tests):
    E=domain(e,n)
    assert len(terms)==len(dict(terms))
    assert all(type(i)is int and i in set(E+ub) and type(v)is int for i,v in terms)
    y=Counter(dict(terms))
    assert all(y[i]>=0 for i in ub)
    z=min(sum(y[i]*v for i,v in c.items())-t*s*c[idx[k]]for c in C)
    r=sum(y[i]*v for i,v in rhs.items())
    print('key/sign/e/n4, upper multipliers, min, rhs, strict target',k,t,e,n,*(y[i]for i in ub),z,r,s*q)
    assert z>=0 and r<q*s
assert len(data)==3
for terms,(e,n),expected in zip(data,[(0,None),(1,9),(1,10)],[5,6,0]):
    E=domain(e,n)
    assert len(terms)==len(dict(terms))
    assert all(type(j)is int and 0<=j<len(C) and type(v)is int and v>0 for j,v in terms)
    a=Counter()
    for j,v in terms:
        for i,k in C[j].items():a[i]+=k*v
    assert all(a[i]==rhs[i]for i in E)
    assert all(a[i]<=rhs[i]for i in ub[:-1])
    assert a[idx['capF']]==expected
    print('control e,n4,4F,capacity,difference',e,a[idx['n',4]],4*a[idx['nf']],4*a[idx['nf']]-a[idx['capF']],a[idx['capF']])
