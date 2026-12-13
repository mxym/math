from position import idx,N,C,rhs,ub,eq,Path,json,Counter
if not __debug__:raise RuntimeError('enable assertions')
terms,data=json.loads(Path('cert.json').read_text())
assert len(eq)==len(set(eq)) and not set(eq)&set(ub)
assert idx['e'] not in set(eq+ub)
s=10**9
assert len(terms)==len(dict(terms)) and all(type(i)is int and i in set(eq+ub) and type(v)is int for i,v in terms)
y=Counter(dict(terms))
assert all(y[i]>=0 for i in ub)
z=[sum(y[i]*v for i,v in c.items())-s*c[idx['e']]for c in C]
r=sum(y[i]*v for i,v in rhs.items())
print('upper multipliers, min, rhs, strict target',*(y[i]for i in ub),min(z),r,s)
assert min(z)>=0 and r<s
xx=[]
for j,n in enumerate(N):
    if n[0]!='pair' or n[1][:2]!=(2,2):continue
    d,a,X=n[1];P,B=n[2:]
    if not P or not B:continue
    if C[j][ub[-1]]==0:
        assert len(P)==len(B)==1 and P==B and X.count(P[0])==1
        xx.append(j)
print('weakened columns',len(xx),'negative with original multiplier',sum(z[j]<6*y[ub[-1]]for j in xx))
print('controls',len(data))
assert len(data)==2
for off,(den,L)in enumerate(data):
    assert type(den)is int and den>=1 and (off or den==1)
    assert len(L)==len(dict(L)) and all(type(j)is int and 0<=j<len(C) and type(v)is int and v>0 for j,v in L)
    a=Counter()
    for j,v in L:
        for i,k in C[j].items():a[i]+=k*v
    assert all(a[i]==den*rhs[i]for i in eq)
    assert all(a[i]<=den*rhs[i]for i in ub[:-1])
    assert a[idx['e']]==den*off
    score=a[ub[-1]]
    weak=score-6*sum(v for j,v in L if j in xx)
    print('control support, denominator, e, numerators n4, strict/weak same4',len(L),den,off,a[idx['n',4]],score,weak)
    assert weak<=0 and int(score>0)==off
