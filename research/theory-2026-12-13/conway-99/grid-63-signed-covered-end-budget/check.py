from cover import idx,N,C,rhs,ub,eq,Q,NN,Path,json,Counter
if not __debug__:raise RuntimeError('enable assertions')
assert (len(idx),len(C),len(eq),len(ub))==(4434,126390,4392,34)
B={i:''.join(str(Q.index(w)+1)for w in k[1]) for k,i in idx.items()if isinstance(k,tuple) and k[0]=='cov'}
assert set(B)==set(ub[3:]) and len(set(B.values()))==31
print('rows/cols/equalities/upper',len(idx),len(C),len(eq),len(ub))
print('words',Q)
print('covered point columns',[(j,''.join(str(Q.index(w)+1)for w in next(iter(NN[j]))))for j in sorted(NN)if any(NN[j])])
S=10**9
for alpha,threshold in [(1,18)]:
    y=json.loads(Path(f'cost{alpha}.json').read_text())
    assert len(y)==len(idx) and all(type(v)is int for v in y)
    assert all(y[i]>=0 for i in ub)
    assert all(y[i]==0 for i in set(range(len(idx)))-set(eq)-set(ub))
    low=min(sum(y[i]*v for i,v in c.items())-S*(alpha*c[idx['e']]+c[idx['Z3']]) for c in C)
    r=sum(y[i]*v for i,v in rhs.items())
    print('alpha/scale/load3/load4/paid/min/rhs/threshold',alpha,S,*(y[i]for i in ub[:3]),low,r,threshold*S)
    print('active subsets',[(B[i],y[i])for i in ub[3:]if y[i]])
    assert low>=0 and r<threshold*S
den,L=json.loads(Path('control.json').read_text())
assert type(den)is int and den>0 and len(dict(L))==len(L)
assert all(type(i)is int and 0<=i<len(C) and type(v)is int and v>0 for i,v in L)
a=Counter()
for j,v in L:
    for i,x in C[j].items():a[i]+=v*x
assert all(a[i]==den*rhs[i]for i in eq)
assert all(a[i]<=den*rhs[i]for i in ub[:3])
obj=a[idx['e']]+a[idx['Z3']]
assert obj>18*den
print('control: support/denominator/original upper/objective/18den',len(L),den,*(a[i]for i in ub[:3]),obj,18*den)
print('numerators e,3Z,g,m,tri,4-lines',*(a[idx[k]]for k in ('e','Z3','g','m','tri',('n',4))))
bad=[(B[i],a[i])for i in ub[3:]if a[i]>0]
assert bad
print('violated subset numerators',len(bad),bad)

