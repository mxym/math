from priced import model,Counter,json,Path
if not __debug__:raise RuntimeError('enable assertions')
idx,N,C,rhs,ub,eq=model()
assert (len(idx),len(C),len(eq),len(ub))==(4403,126390,4392,3)
print('rows/cols/equalities/upper',len(idx),len(C),len(eq),len(ub))
Y=json.loads(Path('certificates.json').read_text())
y=Y[0]
S=10**9
q=[3*c[idx['e']]+c[idx['Z3']] for c in C]
def Z(j):return sum(y[i]*v for i,v in C[j].items())-S*q[j]
def R():return sum(y[i]*v for i,v in rhs.items())
def signs(y):
    assert all(type(v)is int for v in y)
    assert all(y[i]>=0 for i in ub)
    assert all(y[i]==0 for i in set(range(len(idx)))-set(eq)-set(ub))
assert len(y)==len(idx)
signs(y)
minimum=min(map(Z,range(len(C))))
print('first: upper multipliers/min/rhs/threshold',*(y[i]for i in ub),minimum,R(),48*S)
assert minimum>=0 and R()<48*S
def narrow():
    cuts=[len(C)]
    J=[j for j in range(len(C))if Z(j)<=R()-45*S]
    while len(J)<cuts[-1]:
        cuts.append(len(J))
        pos=set();neg=set()
        for j in J:
            for i,v in C[j].items():
                if v>0:pos.add(i)
                if v<0:neg.add(i)
        active={i for i in eq if rhs[i]==0 and i not in pos&neg}
        J=[j for j in J if not any(i in active and v!=0 for i,v in C[j].items())]
    print('budget and simultaneous column counts',R()-45*S,*cuts)
    return J
J=narrow()
for k in ('p','g','line','assign','free','choose','unused','center','terminal','paid'):
    v=[j for j,n in enumerate(N)if n[0]==k]
    print(k,len(v),sum(Z(j)<=R()-45*S for j in v),sum(j in J for j in v))
assert len(J)==245 and len(Y)==5
for (k,t,threshold),(scale,L) in zip([('Z3',1,3),('m',-1,-24),('m',1,27)],Y[1:4]):
    assert type(scale)is int and scale>0
    assert len(dict(L))==len(L) and all(type(i)is int and 0<=i<=len(idx) for i,v in L)
    w=[0]*(len(idx)+1)
    for i,v in L:w[i]=v
    signs(w)
    low=min(sum(w[i]*v for i,v in C[j].items())+w[-1]*q[j]-t*scale*C[j][idx[k]]for j in J)
    r=sum(w[i]*v for i,v in rhs.items())+45*w[-1]
    print(k,t,'scale/upper/extra/min/rhs/threshold',scale,*(w[i]for i in ub),w[-1],low,r,threshold*scale)
    assert low>=0 and r<threshold*scale
assert all(t<=1 and sum(a[-1]for a in E)==3*t for S0,E,z,g,t in [n[1:]for n in N if n[0]=='p']if not z)
print('all zero-free point records have 0/1 clean triangle and exactly 0/3 marked edges')
den,L=Y[-1]
assert type(den)is int and den>0 and len(dict(L))==len(L)
assert all(type(i)is int and 0<=i<len(C) and type(v)is int and v>0 for i,v in L)
a=Counter()
for j,v in L:
    for i,x in C[j].items():a[i]+=v*x
assert all(a[i]==den*rhs[i]for i in eq)
assert all(a[i]<=den*rhs[i]for i in ub)
Q=3*a[idx['e']]+a[idx['Z3']]
assert Q>45*den
print('control: support/denominator/upper/q/45den',len(L),den,*(a[i]for i in ub),Q,45*den)
print('numerators e,3Z,g,m,tri,4-lines',*(a[idx[k]]for k in ('e','Z3','g','m','tri',('n',4))))

