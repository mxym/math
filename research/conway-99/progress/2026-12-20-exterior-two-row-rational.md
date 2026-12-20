# A two-row rational test for the unmarked triangle exterior of a hypothetical Conway graph

Research progress, 2026-12-20. Zhang, Yongxian.

Let F be an actual or proposed pointwise-labeled 60-vertex exterior, W the cubic graph on the 36 removed wing sites, C their 36 by 60 incidence, and N=12I+2J−F−F²=CᵗC. The triangle itself is unordered. A contact row is the characteristic vector of a 10-subset. This test predicts, from F and one or two contact rows alone, which relations must hold between the corresponding wing sites in every completion where they coexist. It does not assume any graph symmetry.

## Two rational values recover three relations

Let L_ij=1 when i,j are in the same wing, 0 otherwise. Set D_ij=1/s when i,j belong to the same connected W-component of size s, 0 otherwise. Components have size s in {6,12,18,24,30,36}. The kernel of Cᵗ is the orthogonal direct sum of (i) wing constants of total sum zero, (ii) W-component constants of total sum zero. Indeed, the wing constants map to global constants since each far coordinate has two contacts per wing. On their orthogonal complement, CCᵗ=(3I−W)(4I+W): W is an undirected cubic graph, and its eigenvalue three space consists precisely of component constants. Every component meets each wing equally often by the inter-wing perfect matchings; thus the component-centered constants are orthogonal to the wing constants. The projectors for (i) and (ii) are L/12−J/36 and D−J/36.

Use the rational Moore–Penrose inverse N⁺. On actual contacts set
h0(i,j)=r_i N⁺ r_jᵗ and h1(i,j)=r_i(I+F)N⁺ r_jᵗ.
Then, writing H_a for the corresponding matrices,
H0=C N⁺ Cᵗ=I−L/12−D+J/18, 
H1=C(I+F)N⁺ Cᵗ=J/4−W+3D.
For the first identity use that C(CᵗC)⁺Cᵗ is the orthogonal projector onto the column space of C. For the second, C(I+F)=2J−WC, N1=60·1 and C1=10·1, therefore H1=J/3−W H0. Now WL=J, WD=3D and WJ=3J.

Explicitly:
* For a single candidate r_i, r_i must lie in the row space of N and (h0,h1) must equal (35/36−1/s, 1/4+3/s) for exactly one permitted s. This identifies its W-component size.
* For distinct rows set d=0 if different components, d=1/s otherwise; write l,w∈{0,1} for wing equality and W adjacency. The two exact values must be h0=1/18−l/12−d and h1=1/4−w+3d. A nonedge has h1≥1/4, an edge has h1≤−1/4. Read w unambiguously, and then d=(h1−1/4+w)/3 and l=12(1/18−d−h0). Require d≥0 of the stated form, w=1 only for d>0, and the two diagonal component-size labels must agree with a nonzero d. The rational signature uniquely labels any surviving pair.
* Failure rejects a proposed row or pair without knowing the other 34 rows or a wing coloring. Passing gives necessary conditions only. For a bank of 36 one must still check Gram sums, W adjacency, components, wings, triangle adjacencies and the full graph identity.
* In particular two completions agreeing on any two contact rows also agree on that pair's wing equivalence, W adjacency and common-component relation, without an upper bound on how many other rows differ. This strengthens the common-row stopping-set observation.

No pseudoinverse routine is needed: for PSD N, choose a column basis indexed I with a verified nonsingular principal minor. For a,b in range N, h0=a_I N_II⁻¹ b_Iᵗ. Membership is checked by exact multiplication against N_I,*. For h1 use (a(I+F))_I in the first factor; I+F preserves range N because it commutes with N. The optional Python verifier uses four small prime choices for basis discovery only, exact rational inversion by fraction-free elimination, and refactors the entire N with integer arithmetic to certify its rank. Failure of all basis probes is inconclusive, not rejection.

## Exact different-parameter positive and negative controls

For the two 243-vertex SRG(243,22,1,2) examples encoded in the verifier, the same 180-point exterior has 120 maximum possible contact cliques of size 18, split into two true banks of 60. In this parameter the wing size is 20 and 20I−W−W² is positive definite on the wing-centered space (all cubic W eigenvalues in [−3,3]); only the two wing-constant relations vanish. Therefore here H0=I−L/20+J/60 and H1=J/3−W, NOT the 99-point formulas. Each actual C has 60 rows, N=20I+2J−F−F² has rank 58, and the exact inverse of the selected principal minor has denominator 5400.

All 7200 ordered same-bank pairs (2×60×60, including two sets of diagonals) give the correct actual wing and W-adjacency labels. Of the 3600 cross-bank pairs (one candidate from each bank, counted once), h0 already excludes 3360; the other 240 pass h0 and fail h1. In fact h1 by itself excludes all 3600 cross-bank pairs. The intersection-size >2 rule alone excludes 1200 (1080 of overlap 4 and 120 of overlap 9). This is an exact example of better pruning, not 99-point data or a solution of the Conway problem.

The standalone Python 3 standard-library script below, saved as `pair_contact_audit.py`, contains the two compressed graph6 instances plus a graph-equation validator and an optional 99-point JSON input mode. No downloads and no floating-point arithmetic. Run python3 pair_contact_audit.py; it prints rank 58, denominator 5400, same-bank 7200, and the cross table. Optional python3 pair_contact_audit.py --candidate99 FILE.json accepts {"far_neighbors":[...60 zero-based neighbor lists...],"candidate_contacts":[...lists of ten far indices...]}; it reports admissible individual rows and pair relations among provided candidates, not a search over F or a graph certification. No known authentic Conway graph was used or claimed.


## Reproduction source

```python
"""Exact contact-pair rewards for a prescribed triangle exterior. Python 3 stdlib."""
from fractions import Fraction as Fr
from functools import reduce
from math import gcd
from itertools import combinations
import argparse,json
def tr(A):return list(map(list,zip(*A)))
def mm(A,B):
    T=tr(B);return [[sum(x*y for x,y in zip(a,b)) for b in T] for a in A]
def basis(A,p=1009):
    E=[[x%p for x in r]for r in A];ind=[]
    for j in range(len(A[0])):
        i=len(ind);k=next((k for k in range(i,len(E))if E[k][j]),None)
        if k is None:continue
        ind.append(j);E[i],E[k]=E[k],E[i];q=pow(E[i][j],-1,p)
        u=E[i]=[v*q%p for v in E[i]]
        for k in range(i+1,len(E)):
            q=E[k][j]
            if q:E[k]=[(x-q*y)%p for x,y in zip(E[k],u)]
    return ind
def iadj(M):
    n=len(M);a=[r[:] + [int(i==j) for j in range(n)]for i,r in enumerate(M)]
    d=1
    for k in range(n):
        p=a[k][k]
        if p<=0:raise ValueError("nonpositive principal pivot; Gram not PSD")
        v=a[k]
        for i in range(n):
            if i==k:continue
            r=a[i];q=r[k]
            a[i]=[(x*p-y*q)//d for x,y in zip(r,v)];a[i][k]=0
        d=p
    B=[r[n:] for r in a];g=reduce(gcd,(abs(x) for r in B for x in r),d)
    return [[x//g for x in r]for r in B], d//g
def gram(F,mu):
    return [[(mu if i==j else 0)+2-F[i][j]-v for j,v in enumerate(r)] for i,r in enumerate(mm(F,F))]
def factor(N):
    for prime in (1009,1013,1019,1021):
        I=basis(N,prime); D=[N[i]for i in I]; S=[[r[j]for j in I] for r in D]; B,d=iadj(S)
        T=mm(B,D)
        if mm(tr(D),T)==[[d*x for x in r]for r in N]:return I,B,d,T
    raise ArithmeticError("no certified principal basis at the four primes; not an infeasibility certificate")
def products(F,N,C):
    I,B,d,T=factor(N); a=[[r[i]for i in I]for r in C]; target=[[d*x for x in r]for r in C]
    assert mm(a,T)==target, "one or more candidates not in range(N)"
    cf=mm(C,F);b=[[row[i]+crow[i]for i in I] for row,crow in zip(cf,C)]
    p=mm(mm(a,B),tr(a));q=mm(mm(b,B),tr(a))
    return p,q,d,len(I)
def colors99(p,q,d,i,j):
    if i==j:
        s=next((s for s in range(6,37,6)if Fr(q[i][i],d)==Fr(1,4)+Fr(3,s)),None)
        return None if not s or Fr(p[i][i],d)!=Fr(35,36)-Fr(1,s) else (s,1,0)
    a=Fr(q[i][j],d)
    for w in [0,1]:
        for size in [0,6,12,18,24,30,36]:
            D=Fr(1,size)if size else 0
            if w and not size:continue
            if a!=Fr(1,4)-w+3*D:continue
            if size and (colors99(p,q,d,i,i)!=(size,1,0) or colors99(p,q,d,j,j)!=(size,1,0)):continue
            for l in [0,1]:
                if Fr(p[i][j],d)==Fr(1,18)-Fr(l,12)-D:return size,l,w
    return None
def read99(path):
    o=json.load(open(path));ns=o['far_neighbors'];ss=o['candidate_contacts'];assert len(ns)==60
    assert all(len(set(y))==len(y)==8 and all(type(j)==int and 0<=j<60 for j in y) for y in ns)
    F=[[int(j in r) for j in range(60)]for r in ns];assert F==tr(F) and not any(F[i][i] for i in range(60))
    assert all(len(set(y))==len(y)==10 and all(type(j)==int and 0<=j<60 for j in y)for y in ss)
    assert len({frozenset(y)for y in ss})==len(ss)
    N=gram(F,12);assert all(N[i][j]==6 if i==j else 0<=N[i][j]<=2 for i in range(60)for j in range(60))
    I,B,d,T=factor(N)
    if len(I)not in range(29,35):return print('rejected: inadmissible exact rank',len(I))
    kept=[];idx=[]
    for h,r in enumerate(ss):
        v=[int(j in r)for j in range(60)]
        if any(not N[i][j]for i,j in combinations(r,2)):continue
        if mm([[v[i]for i in I]],T)[0]!=[d*x for x in v]:continue
        kept.append(v);idx.append(h)
    if not kept:return print('no candidates pass basic gates')
    p,q,d,rank=products(F,N,kept);sel=[i for i in range(len(kept))if colors99(p,q,d,i,i)]
    print('individually admissible (zero-based input index, component size):',[(idx[i],colors99(p,q,d,i,i)[0])for i in sel])
    print('surviving pairs: (indices, common component size or 0, same wing, edge)')
    for i,j in combinations(sel,2):
        k=colors99(p,q,d,i,j)
        if k:print(idx[i],idx[j],*k)
DATA = {"original":"eNp1WE1vGzsM/GnUWm7UIgfF2AR57yQbBpJjgHdxiwD97Y+cISV5bR+abLQSxa+Z4fav7P77Xr9P60db5LzLeVlau+SzHFY5f4su1tzyLktr1V7lJ2n6ti6Hlm2DSKkiOTd9eNcfqdmfa9Yn3Sklq4UstrnIR9LlLHkRWeSob6W9Y0mt66m6Jqz9Fvt1PuuKyOHVjkj+UPtqRF/o8brAtHqy03vsd/b1pYka0ZWL3pfhqr7S/RpOEXGfq9lJ6kYRd77atrQz14RRFHNS5NROAg8sHNus9jV8vEVc1U4kyRc9tzBAO1gQkQari4wUcRd7tI3iIesNYqGIJlZ3JMau/6putUQd9PmUIgn03AIL55kN+o/I//UQkBaPQmsn9c0DYX48FqSkeThMlEeE9H00q7Dlyt4vtKDb7e7zeCVtB4fQDSu8Mh9s5y81rRH7u6qrF2zVCw5m7Mzca93M5rJaZflSn/IlNbRBgoO6UHENwlhqtnzHW+3eImN3k3a21cR0/JJl+ZSxXSvzlFgr2pZ8ztxP45r5o5309/p0vog8o21gx0pg/ljy1GoypFiBsUG3619adHOpIEK7UxNhvaZHbJMdWdGnhqFm1xi+dOUozIr90GbIgr62WwTQ0y17hNLwI38gAEFoxdyQghCiXuiBk21vvkcA2KVhA4tjx56tXrxbckKDrUtGPF5BO/dHuGSWhFg84rIopcW4vCGmHLvAAMBerynQwGyfvFIkBwCyFxfw2FlNvWIWHnlDUs29yjirIS05sXJIg91xwbVR7gIwnXEvEliAJ2ObFRdH3QvReHFHUEkJIlrYid4AhFimvZRjJziqITPeCXH+JOy1BfcFfZ1965WBp0hEZt84s7kD3hvwyHqjeYt/+l4g/BIQRpM0oh0viWW77NT5MEDtPEIwl/dANyo8qDJgjuobg7FtOt7RAYNFA/izFZWJYADeNgg2qGA2o43UOUFblsGTezs5YKshhh31FSzRrOkmWg66QHeAldlanTeQz4mxg0BI1dYA3mOdSQpfdDLvlBKmotk6txRe3nm+k8xcLHRdsM1cL0jAMWhnLhklMvhnrhpFM4hoLhxltDPSVDsIx+9OTVP52JCDo6YKQlNeB1lNRXQ5jpY2ltjITfS1NQdkycCSIAXR3HYqb5SIB7PzVSLVmu1WvThA+VakeCwIO46pmSe4zCKlRTb69RJOdpu6/NOeDu1HeAnduJY2akTyJD9L4BXKupBEwU1b1dMH0BkPljYOZhszMFxxbSOIZLXV6dKpD2YrRhHNwL6fvNZKa3R3dtgtHKVsXHkJb40+rmVUl7/c3WGY7oopl4ObrbhRWDQUpR+1OZEtjfoqIA4iibMb8XXThVxqHiUvebXm56HV+Xerywttf8ZhgW1bMtt/4KL5xxs3kn2Ej+BbN75SBPHj8Ma1Nk5fq7ldt3ZcVBIxO5z6DTiwdPVW6C3XtQOkOusXb920c1zAgtb8dgawRHSkpODksH9ygPB8vh0PLng6Te53yFTOz0DK5P9mcqB2/JgC6NihjpNrM2cPuTdUdLGvnrvaQcTJ3MmFfC135g02v6MJjTLQhDuOpFJNA2jrzijyJXHJHiZqG7DizO9FOk1xbKYU16GXKZDAl38gMNGarhHJZoABZ3egOVk50Pxrog9zcOLebLN3I9k/eNifjjhqwzuwwnod5e7Y02AxoFeFBHd10epWzMCeiLuZiOyPpWMwGPAYlIWPmpzEEzIi2g5LboZg9JAcjPEFNGlTdUm4naOGSBXqQEdlFTY4Ane16na2I9Y/k2zVIVu4n1+fWrdJv0gud6av10nI6hAyajWVVHE6FM057t5gNqSt0LufHbB+nQJ2aNxXWLqd2YbY6dGuWUAuYEHkdtWzsj8a51qXP719yF/KTuX+yXDsoqprjya9LojzjUSZOSX+WbHvtnK3dTMEfneJRNwhkf1KB3XXSrGsPpwP2zD2Y4hmvzM+T7p6Vpe4+6Njl9ESHx0d5mn8L0Huelpd8x5MlV1Y6yysU6MS711hSd4PB84utXWW2rldCfzQ3AqOeTiLdvEtIJoQ36lpnQFChc3e/vGYevkf6gMu5A==","alternate":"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"}
from collections import Counter
from itertools import combinations
from hashlib import sha256
import base64,zlib,json
def decode(z):
    buf=zlib.decompress(base64.b64decode(z)); assert len(buf)==4905
    assert buf[:4]==bytes([126,63,66,114]);n=243
    bits=''.join(f'{c-63:06b}'for c in buf[4:]);assert not int(bits[n*(n-1)//2:] or '0',2)
    adj=[set()for _ in range(n)];ix=0
    for j in range(n):
        for i in range(j):
            if bits[ix]=='1':adj[i].add(j);adj[j].add(i)
            ix+=1
    assert all(len(row)==22 for row in adj)
    for u,v in combinations(range(n),2):assert len(adj[u]&adj[v])==2-(v in adj[u])
    return buf,adj
def selftest():
 from collections import Counter
 C=[];W=[];F=None
 for name,z in DATA.items():
    raw,A=decode(z);R=[0,162,81] if name=='original' else [0,1,2];parts=[sorted(A[x]-set(R))for x in R];U=sum(parts,[])
    far=sorted(set(range(243))-set(U)-set(R));H=[[int(y in A[x])for y in far]for x in far]
    if F is None:F=H
    else:assert F==H
    C.extend([[int(y in A[x])for y in far]for x in U]);W.append([[int(y in A[x])for y in U] for x in U])
 N=gram(F,20);p,q,d,rank=products(F,N,C)
 for s in range(2):
    for i in range(60):
     for j in range(60):
      u=60*s+i;v=60*s+j
      assert 60*p[u][v]==d*(60*int(i==j)-3*int(i//20==j//20)+1)
      assert 3*q[u][v]==d*(1-3*W[s][i][j])
 cross=Counter((60*p[i][j] in (d,-2*d),3*q[i][j] in (d,-2*d)) for i in range(60) for j in range(60,120))
 assert cross==Counter({(False,False):3360,(True,False):240})
 print('243: exact principal rank',rank,'inverse denominator',d,'same-bank 7200; across-bank',dict(cross))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--candidate99',metavar='JSON');args=ap.parse_args()
 if args.candidate99:read99(args.candidate99)
 else:selftest()

```
