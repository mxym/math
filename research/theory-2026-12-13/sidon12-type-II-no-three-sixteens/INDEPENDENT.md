# Independent last-coordinate coefficients

Use the notation, hypotheses and equation numbers of README.md. Assume α,β are independent. By taking them as coordinates and adding the linear terms on the first four variables to those coordinates, use

    A=xy+zt+b+a₀,       R=yt+c+r₀,

with the original constants a₀,r₀. This is a linear change of variables.

## 1. A common sign polynomial

Each fiber of (A,R) is a graph over all x,y,z,t. No nonzero affine function vanishes identically on it: after substituting b,c from the two equations the potential quadratic terms are the independent xy+zt and yt. Thus the coefficients of b,c must be zero and then all coefficients vanish.

Take the same polynomial

    η=xy+xt+yz

on each fiber. Restricting any character of the six variables to the graph adds, up to affine terms on x,y,z,t, a binary combination of xy+zt and yt to η. For bits i,j, the alternating polar of

    η+i(xy+zt)+jyt

in order x,y,z,t has Pfaffian (1+i)i+0·j+1·1=1. All four polarizations are therefore nonsingular. A quadratic with nonsingular polar on four variables has all Walsh magnitudes four: squaring any character sum leaves the zero difference only, by cancellation of the nonconstant linear derivatives. This verifies (4) for the common η, so the affine freedom argument in README.md proves (5).

## 2. One mixed difference

Take the binary mixed difference in b,c, equivalently the coefficient of bc in a square-free polynomial. On V this is the parity of the number of its points over each (x,y,z,t). Its weight is at most wt(V)≤4.

On the right of (5), U contributes at most an affine function. Every f_d has the form (b+P)(c+T), where P=xy+zt+constant and T=yt+constant, with constants depending on the fiber. Hence the coefficient of bc in F is one, and η F contributes η. If ℓ_d=L+i b+j c with L affine in the first four variables, then

    [bc] ℓ_d f_d = L + i(P+1) + j(T+1).

Consequently the difference is η plus a combination of xy+zt and yt and an affine function. Its polar is nonsingular by the same Pfaffian calculation. It has weight six or ten, contradicting the upper bound four. This excludes the independent case.
