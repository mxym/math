from fractions import Fraction as F
from math import comb,floor,ceil
def poly(dim,s,roots):
    # Interpolate product(T_i-d), d=2s(1-z), in normalized zonals.
    def kernels(y):
        G=[F(1),y]; 
        for n in range(1,len(roots)):G.append(((2*n+dim-2)*y*G[-1]-n*G[-2])/(n+dim-2))
        return G
    def V(d):
        ans=F(1)
        for q in roots:ans*=q-d
        return ans
    B=[]
    for i in range(len(roots)+1):
        z=F(i);B.append(kernels(z)+[V(2*s*(1-z))])
    for i in range(len(B)):
        j=next(j for j in range(i,len(B)) if B[j][i]);B[j],B[i]=B[i],B[j]
        d=B[i][i];B[i]=[v/d for v in B[i]]
        for j in range(len(B)):
            if j!=i:
                w=B[j][i];B[j]=[v-w*x for v,x in zip(B[j],B[i])]
    coeff=[b[-1] for b in B]
    assert coeff[0]>0 and all(a>=0 for a in coeff)
    assert sum(coeff)==V(0)
    return [v/coeff[0] for v in coeff], lambda d:V(d)/coeff[0]

Umin=197529
# At most 4 signed norm-14 neutral fields on this face.
Fano=4
ps=[]
for cut in (78,80):
 a,Fp=poly(42,F(650,29),[38,50,52,cut])
 assert all(Fp(d)<=0 for d in range(38,cut+1,2))
 ps.append((sum(a),Fp))
a,Pe=poly(41,F(20),[38,52,54])
assert all(Pe(d)<=0 for d in range(38,81,2))
assert sum(a)==F(533,3)
((cap,X),(bad,Y))=ps
assert (floor(cap),floor(bad),floor(sum(a)))==(1656,1691,177)
# For cutoff78, the point d80 can be left as an actual paid atom:
# for fixed oriented w and marked P and a field f there is at most one g.
# Integer n <= floor(cap+k X(80)) for k different compatible signed 014s.
assert X(80)>0
delta=max(ceil(X(80)),0)
assert delta==16
K=(4158*floor(cap)+21*Fano*delta+693*floor(sum(a)))//36

C=Umin-K;M=(C+1)//2
# A full positive-edge fiber is reflection-invariant, and incomplete lines
# for a cover cost an actual cover incidence. Complete lines are equi-/orthogonal.
linecap=floor(F(41*(400-1),400-41))
assert linecap==45
Ncap=4158*floor(cap)+21*Fano*delta
Cpaid=ceil(F(36*Umin-Ncap-693*2*linecap,40))
assert Cpaid==4043 and (Cpaid+1)//2==2022
print('reflected-edge cover',Cpaid,'matching',(Cpaid+1)//2)
print('nonedge projected cap',cap,'d80 surcharge',X(80),'edge cap',sum(a))
print('independent set <=',K,'cover >=',C,'field-disjoint matching >=',M)

