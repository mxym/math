# Station rank 40: the inverse form cuts the ordinary inventory to 94

Zhang, Yongxian

In a putative SRG(99,14,1,2) of station 7-rank 40, on every palette, the genuine ordinary 016 axes occupy **at most 73 residue directions**, and their total number, counted up to sign, satisfies **D≤94**. Neither a Fano nor an ordinary heavy contact is assumed to exist.

**The full form.** Use the [175-direction signed lift](../2027-01-02-rank40-ordinary-inertia/): the ambient nonsplit four-space has diagonal (1,1,1,3) over F₇, our representatives are of norm two, and the products of distinct actual ordinary axes are the unique lifts φ(0,1,2,3,4,5,6)=(0,1,2,−4,4,−2,−1). Let K have these entries, C=K+14I. The cited exact identity gives C signature (75,100); its positive eigenvalues are 14 and 28+28√2. Hence N=−392C⁻¹ has no eigenvalue below −28. The R-linear ambient ordinary dimension is 44.

Let E be the projector onto ker K. For reproduction the signed off-diagonal entries of 42E, in order of residue product 0 through 6, are (0,2,−1,0,0,1,−2), and its diagonal is 6. The verifier checks E²=E and KE=0; tr E=25 is the known nullity. The corresponding row rule for N is (0,−4,−1,2,−2,1,4), diagonal 20, checked by CN=−392I. Put Z=E∘N (entrywise). It is regular of row sum −4, and on the orthogonal complement of 1 its spectrum lies in {4/3,3,13/3}: the verifier checks that (42Z−56I)(42Z−126I)(42Z−182I) is constant on every row. Thus for any real vector v,
~~~
vᵀZv ≤ (13/3) ||v||² − (Σv)²/21.
~~~

**Why the complement has a negative-eigenvalue budget.** Let O be the r occupied directions, U their complement (u=175−r), B the t occupied directions of multiplicity m>1, and s=r−t. The oriented mean of the m axes in one bucket has squared norm 2+14/m and pairs across buckets exactly as K. Thus its true positive semidefinite Gram is G=C[O]−diag_B(ε) where ε=14(1−1/m)>0. Consider the bordered form
~~~
[ C     I_U     I_B         ]
[ I_Uᵀ  0       0           ]
[ I_Bᵀ  0       diag(1/ε)   ].
~~~
Here I_U,I_B are the indicated columns of the identity. Eliminating the positive B diagonal leaves C−diag_B ε and the U border. The 2u coordinates consisting of U and its auxiliary copies form u hyperbolic planes; removing these leaves just G on O (the U,U block of the inverse of that hyperbolic block is zero). Thus the negative index of the full form is exactly u. Eliminating C first instead gives C and a complement proportional by 392 to
~~~
T = N[U∪B] + diag_B(392/ε).
~~~
Consequently T has negative index u−100=75−r and minimum eigenvalue ≥−28. This argument also allows t=0.

Take v=1 on U, w on B, zero elsewhere, with 0≤w≤1. The compression of diag(v) E diag(v) to U∪B is positive semidefinite and at most I. Taking its trace product with T costs at worst −28 per negative eigenvalue. On the other hand each B diagonal correction contributes (1/7)(392/ε)w²=4m/(m−1)w²≤8w². Together,
~~~
−28(75−r) ≤ 13u/3 + 37tw²/3 − (u+tw)²/21.
~~~
At w=0 this rules out r=74,75. For the total D use w=u/(259−t), always in [0,1]. Within-bucket differences cost D−r independent dimensions orthogonal to every singleton. As in the cited note the s singletons require at least 256s/(336+6s) dimensions. Applying both inequalities to the integer domain 1≤r≤75, r≤D≤r+44, 0≤t≤min(D−r,r) gives D≤94. At D=94 the only remaining (r,t) are (69,25), (70,21..24), and (71,17..21). They are not asserted feasible. Empty families are immediate.

Run `python3 -IBu verify.py` using the standard library. The four-space, real dimension and allowed physical angles are the only geometric inputs. There are no numerical optimization certificates or precomputed eigenvectors.
