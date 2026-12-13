from active import *
s=10**9
out=json.loads(Path('coefficients.json').read_text())
assert len(out)==len(tests)
for terms,(n,k,t,a) in zip(out,tests):
    E=set(eq+ub)
    R=rhs.copy()
    if n is not None:E.add(idx['n',4]);R[idx['n',4]]=n
    assert len(terms)==len(dict(terms))
    assert all(type(i)is int and i in E and type(v)is int for i,v in terms)
    y=Counter(dict(terms))
    assert all(y[i]>=0 for i in ub)
    z=min(sum(y[i]*v for i,v in c.items())-t*s*v0 for c,v0 in zip(C,F[k]))
    r=sum(y[i]*v for i,v in R.items())
    print('n4/stat/sign, upper multipliers, n4 coefficient, min, rhs, strict target',n,k,t,*(y[i]for i in ub),y[idx['n',4]],z,r,s*a)
    assert z>=0 and r<s*a
assert all(a<=2*f+2*h for a,f,h in zip(sizes,P,H))
print('at n4=5: A>=59 but A<=2*14+2*15=58; unrestricted: F>=3')
controls=json.loads(Path('proof.json').read_text())[1]
assert len(controls)==4
for terms,n in zip(controls,(6,7,8,9)):
    assert len(terms)==len(dict(terms))
    assert all(type(j)is int and 0<=j<len(C) and type(v)is int and v>0 for j,v in terms)
    a=Counter()
    for j,v in terms:
        for i,k in C[j].items():a[i]+=k*v
    assert all(a[i]==rhs[i]for i in eq)
    assert all(a[i]<=rhs[i]for i in ub)
    assert a[idx['n',4]]==n
    print('control n4; F H A',n,*(sum(Y[j]*v for j,v in terms)for Y in [P,H,sizes]))

