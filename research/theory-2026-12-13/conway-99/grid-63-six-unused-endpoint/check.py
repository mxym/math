from physical import idx,N,C,rhs,ub,eq,Path,json,Counter
out,data=json.loads(Path('proof.json').read_text())
assert len(out)==4 and len(data)==4
assert len(eq)==len(set(eq)) and not set(eq)&set(ub)
print('rows, equalities, upper, columns',len(idx),len(eq),len(ub),len(C))
s=10**9
for terms,(e,t,u) in zip(out,[(1,-1,-7),(1,1,8),(0,-1,-4),(0,1,10)]):
    rhs[idx['e']]=e
    assert len(terms)==len(dict(terms))
    assert all(type(i)is int and i in set(eq+ub) and type(v)is int for i,v in terms)
    y=Counter(dict(terms))
    assert all(y[i]>=0 for i in ub)
    z=min(sum(y[i]*v for i,v in c.items())-t*s*c[idx['n',4]]for c in C)
    r=sum(y[i]*v for i,v in rhs.items())
    print('e/sign, upper multipliers, min, rhs, strict target',e,t,*(y[i]for i in ub),z,r,s*u)
    assert z>=0 and r<s*u
rhs[idx['e']]=0
for terms,n in zip(data,(6,7,8,9)):
    assert len(terms)==len(dict(terms))
    assert all(type(j)is int and 0<=j<len(C) and type(v)is int and v>0 for j,v in terms)
    a=Counter()
    for j,v in terms:
        for i,k in C[j].items():a[i]+=k*v
    assert all(a[i]==rhs[i]for i in eq)
    assert all(a[i]<=rhs[i]for i in ub)
    assert a[idx['n',4]]==n
    print('control n4/support, upper',n,len(terms),*(a[i]for i in ub))

