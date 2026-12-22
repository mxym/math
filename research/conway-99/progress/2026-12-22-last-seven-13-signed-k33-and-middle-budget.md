# The signed Fano-bin rectangle graph contains no K3,3

Rank 38 last exactly seven-palette; f and g denote neutral genuine 020 fields. This constrains the product-13 part of the joint physical tariff, not the existence or nonexistence of a graph. The intermediate tariff here is the sum of actual direct, cubical, and four-line prices at the other four high angles: 7,9,10,12.

Use the orientations, 28 splits, and 350-vector quadratic quotient of fe72c1f2b83db70b335e1752039ba1b877e8fc6e. For one oriented Fano v an actual pair f_i,g_i with f_i-g_i=v is a source; p_i=(f_i+g_i)/2 is canonical. We have p_i·p_i=33/2, p_i orthogonal to v; modulo 7 in v-perp/v it is the norm-six vector represented by f_i. Within a split distinct vectors have product 2,3,5 (physical f_i products 9,10,12). A four-line rectangle with its two 13 sides indexed by sources i,j has w=±p_i±p_j and norm28. Thus |p_i·p_j|=5/2; the two quotient vectors have product +1 or -1, and fixing the relative sign of midpoint orientations fixes WHICH of those two residues. Each source pair gives at most one rectangle: exactly one choice of the relative sign can have this norm; w up to overall sign and both source midpoints then determine all four fields and the w partition. Same-bin pairs give none by 56e34606ce920cc21860e0980e615a4733ff852a.

In the signed tangent incidence graph between any two bins, fix either one of the two target scalar products. It contains no complete 3 by 3. Indeed, fix two source vectors from the first bin with product t. The finite check below gives maximum within-bin clique sizes 2,2,6 among their common signed neighbors for t=2,3,5 respectively. At t=5 the six common vectors have degree exactly two and no triangle in the product-5 graph. If a K3,3 existed, every pair on each side would have to have product 5 because it has three common members on the other side. But the three points opposite any chosen pair would form precisely the excluded product-5 triangle. A common minus sign reduces to the plus sign by negating the entire other bin. The norm-six vector orbit is transitive; ordered pairs with t=2,3,5 have nonsingular two-space (36-t² ≠0 mod7), so each product has a single isometry orbit by Witt extension. The same finite program gives at most six actual neighbors in another bin even if BOTH tangent signs are allowed.

For completeness the second checker specializes the actual Fano restriction criterion used in 9d78bf5b0f329a467806a461623e8bcfd018284b to an adjacent doubled rectangle. Nonadjacent double 13 rectangles have already been excluded (181a8ba667197519c77eabbe50915e976fe93879). If t,s are the adjacent +2,-2 roots of w, y=d_t-w and y'=w+d_s are true123, both positive at t and s off the Fano. Their restrictions to the Fano are respectively minus/plus the signed sum of the two split patterns, with the two parents of their respective roots decreased by 1, or unchanged at a blind root. A bright root has one parent on each shore; its parents must have the sign allowing this subtraction on the restriction of w. A blind positive double is common to two positively oriented sources (all canonical off-Fano dark entries are positive); the analogous negative root requires both opposite orientations. The maximum four restricted positives is forced because t,s are distinct external positives. Each restricted 123 has no internal positive edge (its only positive edge is already ts) and at most two negative edges. For each restriction, with common signed sum c on either Fano shore, p_B,n_B the positive/negative blind counts satisfy n_B=p_B-3-6c, and the remaining 6 positives and 17 negatives are split into support, blind and height-one points. The equation A y=-4y-2 implies every blind positive needs at least six bright negatives, every blind negative at least two bright positives; every bright point sees three blinds. The signed degree bound at each negative Fano site and the forced two bright positive root incidences give the max conditions in possible(); a blind negative's two bright positive neighbors also consume one of two host common-neighbor slots for a positive pair. These are only necessary conditions. Enumerating the 378 pairs of unsigned splits: at Hamming distance 4,6,8,12 between canonical 14-sign words, respectively 84,84,168,42 split pairs survive, and each allows only the relative midpoint sign opposite, opposite, opposite, same for adjacent doubles. Thus EVERY adjacent doubled edge for a fixed bin pair is subject to a single K3,3-free test. For the upper bound below single doubles may freely use BOTH signs; no use of a one-sign assertion for singles.

Explicit local caps: with bin populations m,n between zero and eight let A=min(mn,6m,6n). Let Z be the largest e≤A such that the minimum possible sum of binom(deg,3) for e incidences on m rows is ≤2 binom(n,3), and similarly after interchanging sides. The minimum is obtained by balanced integer degrees. Thus at most A rectangles occur and at most Z can be doubly priced; they contribute at most 9A+19Z altogether.

For each Fano in the graph choose its 28 bin populations m_i. Put F_v=sum binom(m_i,2). Within one bin the seven private sites in f and the seven private sites in g each induce K4,3 minus a three-edge matching (this also follows by inspecting all 28 sign words in the second checker). On each side the three physical squares together support nine ordered square/corner/additional-neighbor flags using five distinct sites. The two copies of every same-bin source pair give two actual intermediate pairs of angle 9,10 or 12, paying at least six per flag (tariffs in 4b20bc3f78c90b011ae49754683bb7012f88e5b0). For fixed v no flag is counted twice since a physical 020 line has at most one 13 neighbor with difference v. For distinct Fano lines their whole supports intersect in only four sites on this palette, so none of the five-site flags repeat. Therefore the genuine intermediate tariff is at least 108 sum F_v. Its other lower bound is 357523+22B minus the entire 13 price, where B≥0 and 357523 is the public physical demand (634ea566b994788bf697e9a64678fe1b31dc59e0). The 13 direct/cube price per source is at most 672, and its four-line price is bounded above by the preceding sum over bin pairs.

The JS checker evaluates all 30,260,340 unordered profiles of bin sizes and combines up to two Fano lines, discarding the nonnegative +22B. For d=0,1,2 this gives respectively 357523,31320,23652 as lower bounds on the intermediate weighted tariff. These are NOT numbers of different fields and NOT exclusions.

```python
from itertools import product,combinations
D=(1,1,1,3)
ip=lambda a,b:sum(x*y*d for x,y,d in zip(a,b,D))%7
V=[p for p in product(range(7),repeat=4)if ip(p,p)==6]
assert len(V)==350
x=V[0]
def clique(L):
 E=[sum(1<<j for j,w in enumerate(L)if ip(v,w)in(2,3,5)) for v in L]
 best=0
 def run(P,n):
  nonlocal best
  best=max(n,best)
  while n+P.bit_count()>best:
   b=P&-P; P-=b;run(P&E[b.bit_length()-1],n+1)
 run((1<<len(L))-1,0)
 return best
L=[p for p in V if ip(p,x)in (1,6)]
assert len(L)==98 and clique(L)==6
for t,ln,cl in [(2,6,2),(3,8,2),(5,6,6)]:
 y=next(p for p in V if ip(x,p)==t)
 L=[p for p in V if ip(x,p)==ip(y,p)==1]
 assert len(L)==ln and clique(L)==cl
 if t==5:
  assert all(sum(ip(v,w)==5 for w in L)==2 for v in L)
  assert all(not all(ip(v,w)==5 for v,w in combinations(T,2))for T in combinations(L,3))
print('PASS: signed tangent graph between distinct bins is K3,3-free')
```

```python
from itertools import combinations
from collections import Counter,defaultdict
X=range(7); A=[{j for j in X if (j-i)%7 not in (0,1,3)} for i in X]
patterns=[]
for X0 in combinations(X,4):
 for Y0 in combinations(X,4):
  if sum(len(A[i]&set(Y0)) for i in X0)!=7:continue
  z=tuple(1 if i in X0 else -1 for i in X)+tuple(1 if j in Y0 else -1 for j in X)
  patterns += [z,tuple(-a for a in z)]
D=defaultdict(list)
for i,j in combinations(range(56),2):
 if i//2!=j//2:D[tuple((a+b)//2 for a,b in zip(patterns[i],patterns[j]))].append((i,j))
assert len(patterns)==56 and not (0,)*14 in D
assert Counter(map(len,D.values()))=={1:1260,2:126}

from functools import cache
@cache
def possible(y,pBmin,pHmin,px1,px2,py1,py2):
 c=sum(y[:7]);pc=y.count(1); nc=y.count(-1)
 if c!=sum(y[7:]) or pc>4:return False
 if any(y[x]==y[7+z]==1 for x in X for z in A[x]):return False
 if sum(y[x]==y[7+z]==-1 for x in X for z in A[x])>2:return False
 nx=[max(0,2+sum(-y[7+z] for z in A[x])) if y[x]==-1 else 0 for x in X]
 ny=[max(0,2+sum(-y[x] for x in X if z in A[x])) if y[7+z]==-1 else 0 for z in X]
 for pB in range(pBmin,7-pc):
  nB=pB-3-6*c; pH=6-pc-pB; nH=17-nc-nB
  if not 0<=nB<=15-pB or min(nH,pH-pHmin)<0: continue
  if pB and nH<6 or nB and pH<2 or 2*nB>3*pH or 6*pB>3*nH or nB>pH*(pH-1):continue
  if sum(max(nx[z],[px1,px2].count(z))for z in X)>pH or sum(max(ny[z],[py1,py2].count(z))for z in X)>pH:continue
  return True
 return False
G=defaultdict(list)
for d,pairs in D.items():
 for i,j in pairs:
  pp=[(x,z)for x in X for z in X if d[x]==d[7+z]==1]
  nn=[(x,z)for x in X for z in X if d[x]==d[7+z]==-1]
  if i%2==j%2==0:nn.append((-1,-1))
  if i%2==j%2==1:pp.append((-1,-1))
  h=[]
  for t in nn:
   for s in pp:
    # if either position blind, code as -1
    a=[-z for z in d];b=list(d);ni=0
    for vec,pt in [(a,t),(b,s)]:
     if pt[0]>=0:vec[pt[0]]-=1;vec[7+pt[1]]-=1;ni+=1
    if possible(tuple(a),2-ni,ni,t[0],s[0],t[1],s[1])and possible(tuple(b),2-ni,ni,t[0],s[0],t[1],s[1]):
     h.append((t,s))
  if h:G[i//2,j//2].append((i,j,h))
print('adj bin pair',len(G),Counter(sum(i in edge for edge in G)for i in range(28)))
print('orient',Counter(len(u)for u in G.values()))

assert Counter((sum(a!=b for a,b in zip(patterns[2*k],patterns[2*l])),tuple(sorted(set((i%2)^(j%2)for i,j,_ in rec))))for (k,l),rec in G.items())=={(8,(1,)):168,(4,(1,)):84,(6,(1,)):84,(12,(0,)):42}

```

```js
function table(){const C3=x=>x<3?0:x*(x-1)*(x-2)/6,bb=(x,n)=>(n-x%n)*C3(Math.floor(x/n))+x%n*C3(Math.ceil(x/n));let z=[],c=[];for(let i=0;i<=8;i++){z[i]=[];c[i]=[];for(let j=0;j<=8;j++){let u=Math.min(i*j,6*i,6*j);let m=u;while(m>0&&(bb(m,i)>2*C3(j)||bb(m,j)>2*C3(i)))m--;z[i][j]=m;c[i][j]=9*u+19*m;}}return [z,c]}
function enumerate(){let [z,c]=table(),h=Array(9).fill(0),best=Array(785).fill(0),cnt=0;
function go(n,k,r,w){if(!k){if(w>best[r])best[r]=w;cnt++;return}
let cross=672*k;for(let j=k+1;j<=8;j++)cross+=h[j]*c[k][j];
for(let t=0;t<=n;t++){h[k]=t;go(n-t,k-1,r+t*k*(k-1)/2,w+t*cross+t*(t-1)/2*c[k][k]);}h[k]=0}
go(28,8,0,0);return [best,cnt]}

let [best,count]=enumerate();if(count!==30260340)throw 0;let answers=[];
for(let d=0;d<3;d++){
 let q=Infinity;
 for(let f=0;f<=(d?784:0);f++)for(let g=0;g<=(d===2?784:0);g++)
  q=Math.min(q,Math.max(108*(f+g),357523-(d?best[f]:0)-(d===2?best[g]:0)));
 answers.push(q);
}
if(JSON.stringify(answers)!=='[357523,31320,23652]')throw answers;
console.log(answers);

```

Independent full replay passed both Python checks and the JS enumeration of 30,260,340 profiles, including the stated three minima. A separate JavaScript calculation also checked all 56 private-block instances (both sides of all 28 bins): exactly three squares and nine five-site flags per block.
