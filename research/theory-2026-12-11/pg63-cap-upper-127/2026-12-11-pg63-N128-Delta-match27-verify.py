#!/usr/bin/env python3
"""Integer certificate for the PG(6,3) bound 134. Python 3.10+, stdlib.
External geometric theorems are enumerated in the accompanying proof.
Do not run with -O: successful replay checks exact assertions.
"""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

n = 135
V = list(product(range(3), repeat=5))
S6 = list(product(range(3), repeat=6))
def scale(a, u): return tuple(a*x % 3 for x in u)
def add(u, v, a=1): return tuple((x+a*y) % 3 for x,y in zip(u,v))
def dot(u, v): return sum(x*y for x,y in zip(u,v)) % 3
def norm(u): return scale(next(x for x in u if x), u)
def projective(s): return [a for a in s if any(a) and next(x for x in a if x)==1]
def cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(
        norm(add(a,b,s)) in Z for a,b in combinations(X,2) for s in (1,2))
def affine_cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(scale(2,add(a,b)) in Z for a,b in combinations(X,2))
def rank3(rows):
    A=[list(v) for v in rows]; k=0
    for j in range(len(A[0])):
        r=next((l for l in range(k,len(A)) if A[l][j]),None)
        if r is None: continue
        A[r],A[k]=A[k],A[r]
        A[k]=scale(A[k][j],A[k])
        for l in range(k+1,len(A)):
            if A[l][j]: A[l]=add(A[l],A[k],-A[l][j])
        k+=1
    return k
def quadratic_rows(X):
    return [tuple(a[i]*a[j]%3 for i in range(5) for j in range(i,5)) for a in X]
T=set("123 124 245 345 135 146 156 236 256 346".split())
def supp(a):return ''.join(str(i+1) for i,x in enumerate(a) if x)
P6=projective(S6)
Hill=[a for a in P6 if supp(a) in T or all(a) and a.count(1)%2==0]
assert len(Hill)==56 and cap(Hill) and all(dot(a,a)==0 for a in Hill)


# Normalize a quadric with the literal q restriction; V coordinates omit p's first nonzero index.
def model(p):
 j=next(i for i,a in enumerate(p) if a)
 strip=lambda a:a[:j]+a[j+1:]
 ins=lambda y,t:y[:j]+((t-dot(p[:j]+p[j+1:],y))%3,)+y[j:]
 X=sorted({norm(strip(a)) for a in Hill if not dot(p,a)})
 A=sorted({strip(scale(dot(p,a),a)) for a in Hill if dot(p,a)})
 U=sorted(u for u in V if not dot(ins(u,1),ins(u,1)))
 assert len(X)==20 and len(A)==36 and set(A)<=set(U)
 return X,A,U
def bits(s):
 while s:
  b=s&-s;s^=b
  yield b.bit_length()-1



from itertools import permutations
p=(0,0,0,0,0,1);X,A,U=model(p); I={a:i for i,a in enumerate(A)};IV={v:i for i,v in enumerate(V)}
M=set()
for perm in permutations(range(5)):
 for s in product((1,2),repeat=5):
  f=lambda v:tuple(v[j]*t%3 for j,t in zip(perm,s))
  if {f(a) for a in A}==set(A) and {norm(f(x)) for x in X}==set(X):
   M.add(tuple(IV[f(v)] for v in V))
assert len(M)==160
seen=set(); reps=[]
for j in range(243):
 if j in seen:continue
 U={f[j] for f in M};assert not seen&U and j in U
 seen|=U;reps.append((j,len(U)))
assert len(seen)==243


data="0 1 xpl3jgv3s4txs0vbztm8iidurrepymg4kdnz5581120gj221qqf6syu7weernbhoodffqccpaa7h6n994\n0 2 fffqqquuussshhhzzz222kkkmmmvvv000444eee777tttbbbgggcccdddxxxiii111ooo666jjj888999\n1 1 mmtngpjq7vn0549lluysfopdsk38a6xvedjvkir7wqzzgwfauulaekt5xgdsccohx2pthqby985iy1e7i\n1 2 ecfsozze67fwmx84tibrgq7llq7js4yi2k0soytgbrv3nwvoxka3nvcmhr6m8891hxajqngc6zeh4ui2y\n4 1 0462654hk6817kc80aa29bngclwddrffphcsiy0jr7kiql7enezovippfqxlrbystntj8vqjxauyzhzom\n4 2 b04t5j9lzcffrro3iy870ks1eddpqp628ajrfbtuuv286xwwlz904bjt5nmm7pk4a2hggy3i1ksiy3z9l\n12 1 5lebclvqhmiqqf3du6xg17mc0ddw0wazuuk21efr9y6jm9pz4wpgo5enxfx9lr8thao4vnaipvg267z8s\n12 2 do00pcggjp5kifmt9fl2s805ku15lrwzw1qexblyc7biosd9e1qfmiryu7thury9sdm7p2kto8g6a2cw4\n13 1 0541oq2464pv5ru7hm8gc908bjec9ndblf1dgiyhvbinrjdsks0nz5ok9p7trc2s8pvyfwxhx2zywizfa\n13 2 pib8pgusto4knjcklmsc8yh0fz7zvo0dpxanjbr5fxb24v6h905qyv782tushr94wdc5w1ofmklined7y\n37 1 zbrj5hvtif9jun9431qqnggt78aehop2wdms3fkiamxibyyf6dcrk48jl240s7u968trenx25zxhs6avz\n37 2 2vd4zi55a69574b8779rkbmrdp6ex9geehlji3pjhlk6vljhmcnn1xoyzpi3rbmswuun4vd2wusyk0zoy\n40 1 0942b53kj4nk6qp8pv9rubyocczdv0egqfu1gfrhxaj4gk8dn6moebponr2xsthtwlusivh7x0tyd6zzc\n40 2 j8vybdegfuf2w9cilg2xk8dwvj84333uetqqoe6f2uky1avh909pzzgil1kyh7xsooxh7z5j\n121 1 gjjjknuhv5d3ktxrz6pgpxvbnos9xec71al08wc7i4yfto6fz5kvamsmyhroterluzw9de8714qd08f19\n121 2 dhrgod97io6q0d51bl2g1e8aq3u41fla3nczzv472cru2fqgyx0pfhwp8czntee5ib3n96m68wpi97x0y\n122 1 ww04k8b4xvv5k6acry55v38si13sfro3kmmet7i1bu00wea47d1dgcpqbgpor2l9ojftpan2hefncg6i7\n122 2 dznxgikjs51fia602he9atik95gsdcmmrwp94c0an1fse6qpzem3wwqv2bttv8vc0427dhkup6qghy1f5".splitlines()
assert len(reps)==9 and len(data)==18
base36='0123456789abcdefghijklmnopqrstuvwxyz'
for (q,sg),row in zip(((j,s) for j,t in reps for s in (1,2)),data):
 jj,ss,l=row.split();assert (q,sg)==(int(jj),int(ss))
 if (q,sg)==(40,2):
  L=[(a,b,I[z]) for a,x in enumerate(A) for b,y in enumerate(A) if (z:=scale(sg,add(add(x,y),V[q],-1))) in I]
  n=[int(d) for d in "013200000200011201221300100010000310300010200011100030000000031030001000000000310000000004002000001140022000003100000004000200020001001201000040040000301101020001300200200"]
  assert len(L)==len(n)==171 and sum(n)==108
  for b in range(3):
   assert max(sum(u for v,u in zip(L,n) if v[b]==j) for j in range(36))<=4
  continue
 W=[tuple(base36.index(z) for z in l[i:i+3]) for i in range(0,len(l),3)]
 assert len(W)==27 and all(len({z[i] for z in W})==27 for i in range(3))
 assert all(add(A[a],A[b])==add(V[q],A[c],sg) for a,b,c in W)
print('N128 Delta fractional cover >=27 exact: 243 shifts × both signs, 17 matchings plus one denominator-four dual')
