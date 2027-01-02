"""Rank-38 original 137 histogram, all palettes. Works over scalars or affine row vectors."""
from math import comb
C=((1,-2,1),(-2,4,-2),(1,-2,1))
def census(T,E,H,Q,P,I,K,U,Delta,R,V,c=0):
 """Numbers at (p,q)=number of +2,-2 entries, excluding negative triples.
  T genuine original 123, E its positive edges, H original 222,
  Q original 446, P those with paired zero neighbours of its positive,
  I independent-positive genuine original 339, K genuine original 236,
  U unoriented genuine original 028, Delta the *original* surplus,
  R composite edge count 693a486, V the (++0 middle) count 8316a2837.
  c = n22, or zero for a signed baseline for the first three moments."""
 J=T+E-P;M=3*I+J+2*(Q-P);W=9*T-5*E
 h=3*(K+M)-(R-4*E)
 A=7*K+6*M+66*T-2*E
 W2=9*T+3*E;v2=15*T-E
 n02=3*I+Q-P-V+c;n12=V+2*J-2*c
 n01=K+2*h+W-2*n02
 n11=A-(K+2*h+W)-W2-2*n12
 return ((K+Delta+77*H-n01-n02,n01,n02),
         (28*U+114*T-26*E-n11-n12,n11,n12),
         (v2-W2+c,W2-2*c,c))
def moment(a,H,k):
 return sum(comb(13-3*p-q,k)*a[p][q]for p in range(3)for q in range(3))+comb(10,k)*77*H
def signed_clamp(a):
 """Integer bounds on n22 from nonnegativity of the 9 entries of census(...,c=0)."""
 lo=max(-(a[p][q]//C[p][q]) for p in range(3)for q in range(3)if C[p][q]>0)
 hi=min(a[p][q]//(-C[p][q])for p in range(3)for q in range(3)if C[p][q]<0)
 return lo,hi
