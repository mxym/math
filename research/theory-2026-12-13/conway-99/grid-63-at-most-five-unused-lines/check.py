from cover import *
s=10**9
terms=json.loads(Path('coefficients.json').read_text())
assert len(terms)==len(dict(terms))
assert all(type(i)is int and i in set(eq+ub) and type(v)is int for i,v in terms)
y=Counter(dict(terms))
assert all(y[i]>=0 for i in ub)
z=min(sum(y[i]*v for i,v in c.items())+s*q for c,q in zip(C,cost))
r=sum(y[i]*v for i,v in rhs.items())
print('upper multipliers, min, rhs, threshold',*(y[i]for i in ub),z,r,-5*s)
assert z>=0 and r< -5*s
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
    gap=sum(cost[j]*v for j,v in terms)
    print('control n4/n3/covered/excess',n,a[idx['n',3]],gap+a[idx['n',3]],gap)
    assert gap>=6

