# Four prisms and one six-rung ladder: candidate far-triangle footprints

Research progress, 2026-12-20. Zhang, Yongxian.

Normalize the P→Q and Q→R transfers to the identity on 12 labels. Let the R→P transfer preserve physical labels 0..7 pointwise, interchange mate-pairs {8,9} and {10,11}, with either net sign twist. Four isolated triangular-prism components and one 12-site ladder result. Consider a *given* far triangle monochromatic on the first three prisms; the fourth cannot also be monochromatic by the general four-sign bound. Orient the selected face in each of the first three prisms positively. In the fourth prism there are two cases up to wing/site gauge: signed letters (0,2,5) (three colors, one sign odd) and (0,1,2) (one repeated color) where signed label = 2·physical wing+sign bit. In the 12-site ladder use six-site marks, taking in each color 3 minus its count in the fourth prism. Remaining normalization uses proven automorphisms of the 12-site ladder inducing a common permutation of wing colors, stabilizing those fourth-prism signed marks. Canonicalization is by exhaustive finite permutation/adjacency checks, not a graph-automorphism assumption.

From the four groups (untwisted distinct / repeated; twisted distinct / repeated), normalized terminal-footprint counts are 39/24/34/24=121. The exact rational qᵗd≤15/4 gate rejects 23/18/25/19=85. Five further untwisted cases (4/1) pass this energy gate but give integer residue certificates as in the [general projection formula](2026-12-20-arbitrary-shell-exterior-triangle.md). The three omitted mono face signs contribute an odd multiple of ¼ to b·d and μ=¼, so reduce remaining one 4th-prism letter and the two terminal sites modulo ½; their pair quotas are known in G. Of 31 remaining footprints, six more (three repeated-color in each twist) fail the full contact incidence counts for the 3 points of T, their 18 distinct exterior neighbors and 39 other exterior points. In notation of the general note, T-site totals are c, neighboring totals 6·1−3c−Wc. Exact separating vectors have strictly positive rhs pairing after any maximum positive value over one word is charged at most 60 times. This leaves 12/2/9/2=25 candidate footprints under the screens, with no claim of feasibility. This is a conditional footprint exclusion only, not an excluded shell or a solved graph.

## Exact replay

Save the following as `exact_replay.py` and run `python3 exact_replay.py`. It rebuilds all 121 footprints and the representative contact-word lists for both twists, and checks the energy and all separating inequalities with exact arithmetic. The encoded integer vectors are certificate inputs; replay does not call an optimizer.

```python
"""Original exact checking program: 4 isolated prisms + a 12-site ladder. Python 3 standard library."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import lcm
def W_from_transfers(p,q,r):
 n=len(p);W=[set() for _ in range(3*n)]
 for w,p0 in enumerate((p,q,r)):
  assert sorted(p0)==list(range(n))
  for i,j in enumerate(p0):
   u=w*n+i;v=((w+1)%3)*n+j;W[u].add(w*n+(i^1));W[u].add(v);W[v].add(u)
 return W
def comps(W):
 unseen=set(range(len(W)));out=[]
 while unseen:
  block={next(iter(unseen))};front=set(block)
  while front:
   nex={j for i in front for j in W[i]}-block;block|=nex;front=nex
  out.append(sorted(block));unseen-=block
 return out
def solve(M,b):
 n=len(b);a=[[Q(x) for x in row]+[Q(t)] for row,t in zip(M,b)]
 for i in range(n):
  j=next(j for j in range(i,n) if a[j][i]);a[i],a[j]=a[j],a[i];p=a[i][i];a[i]=[t/p for t in a[i]]
  for j in range(n):
   if j!=i and a[j][i]:
    p=a[j][i];a[j]=[u-p*v for u,v in zip(a[j],a[i])]
 return [v[-1] for v in a]
def projection(W,C,root=3,far=60):
 # For SRG(99,14,1,2) root=3,far=60. For the known positive control (243,22,1,2) root=4,far=180.
 n=len(W); assert len(set(C))==18 and all(len(N)==3 for N in W) and all(i in W[j] for i in range(n) for j in W[i])
 fdeg=8 if far==60 else 16; assert (root,far) in ((3,60),(4,180));q=[Q(int(i in C))-Q(18,n) for i in range(n)]
 d=[None]*n
 for block in comps(W):
  X=[[root*(i==j)-int(j in W[i]) for j in block] for i in block];b=[q[i] for i in block]
  if root==3:
   if sum(b):raise ValueError('imbalanced exterior-triangle footprint on a component')
   X[0]=[1]*len(block);b[0]=0
  sol=solve(X,b)
  for i,t in zip(block,sol):d[i]=t
 assert all(root*d[i]-sum(d[j] for j in W[i])==q[i] for i in range(n))
 en=sum(t*u for t,u in zip(d,q));center=Q(3*(fdeg-root),far);bound=(2*root+1)*(3*root-6+3*center-en);return d,center,bound
def scaled(d,center):
 den=lcm(center.denominator,*[x.denominator for x in d]);return den,int(den*center),[int(x*den) for x in d]

from itertools import permutations,combinations_with_replacement
from collections import Counter
import json,base64,zlib
RES=["eJzNV8FuHCEM/ZVqzyCBDQzzLdEeKjWHSG166f+rg58xsJk000sbkRgwxhjmPcM+PT0FRy7f3VFHl1xxu4vx7lJwJYUQ3C3c2lhw/ui6SIegZKJZ9HI2JnNK7/mqKunROpjE1RjxpWulJ4Z9vk8WjOjF8Woy9GI2zxh9j7BUJpO1B2EN0vBQzbazDyYZ1mqd9S/XaqWfXO3nYA0RVnW7tUw2d3f8rTgpbnPV7QKT2+vPX1+ev7/8eHn9+uv52221JcFUFUzFevRzkOhvsfDhu4Er13wochApbb/z6OTMLcIU2xY2lg+dWkWUTfpEPCb6IlP2dkqlSZlrQjSRpOJt62qqTbNBL4vGTFEAI8uKEZdzD/GPUyUURIWAsB1sDZuKLAdwwHafKih9qYJelo8dqxCj1Ie2R6eSACnTNJCTEmQns1DzInTgsjZ1KV0YbuCyOzGnnzg2yUogOqqlk4N0UG2gkS86UdWQa1lM35CDpiRKV9jRmBQD2MHx+NwrO4BvsEOhBUxpJ2XDL5gAcoA7oleEJukAhEYFAebgCUwOD/vgFKBaJrJNvpVwilNKnRwT4GOpgxyDf6DHwiHEsI9YaVuCGpVS0XBxAi/eywKvAABMuNJJCqcZs2cIw8hA2ORonYTepw6ulbfo95BgQGQ4TsB/58HCo7Uspqe02PQeKNdosRstLlrHa9Z5urxStTeOz/Y4QK6RdBTmO9nLV/U4OOpNOaeyCLwu9CqeHiyrFdnjhsu6TnpvZDyMHj0+RvkYzOO/T/aI8EwPDmhtPsQ91sMwk/mbvY7m2fz/vX4r64toaSzvoFkxlROQZ0vnF3J/NkZ8DFuebooP+cMT2a64zniiXWKbWV8hMow/InJ0JNZ4KYLI/K7vYb2Z9UFYV3MxLie8k0WxCVIY6U7yLkhfcL/jQV0HrxjZuv9e6RLIwfyAJMrJMj1lYApJsICag6zSZAmqbOIowtFIpoQwcS8A3GLpWXVNcp13YUtB4UmThTjFxhL2FDMMRKkSL6EwcsEQyiX7GXfIfXBW7wxMjeMXiQQuxjg2LqvXlIv56wtnS7XtcPX+se2iqQcgEWDnckP1c5FZEZ1aLSTC1co4xLymyFjqmMT44WpZQVbFB/X41BMMSLayw9azXou7RbsWtWuVJYuO3/xXaM8d7QFov2h9yXeZmXTG0vtvvIFWNA==","eJyV0LEOgCAMBNBfMc43UGJRvoUwmMhAorjw/xHFwUnK1OXlcj3nnIIGe5RLMJixwHpMCmM68xD2eMS05rCNhXysxlS0BSkP1hJ9J/doeTaXJvLsV5Nc20cLJuGuJ1/9W4SgH13nq5MQmxavP/ZzEvKuMqbJ/QWqxK9R"]
FULL=["eJy9WAtu5SoM3RBIAWwMa6m6/22MDwQuv6TV07xRa19IjDH+k6+vr8s447+N/pKJJplsnNOpddd1mYoLIp/NZ/ZB+YZxQcUhRRMkVTIrLujIYUAgyPOKTN7YxJWYdWBddniSDF33LOU8SlQ3IeXGytvGjia+rIi8q9QSlVpIFGXIROkg94gjR+NJBQmhM+bM0/xWD62auX82TT6ikTJ7KdAnT7vYey87zerfL1mfJVTdq0kCdqRwb39RJyPjmU1yzuQ4rAIJYNtV1JIAy6Js8+EM2fs69TkYyUolSdddFVbq3WARjE96jcpYPtvArzg9aF9CMr9metPIieewaOVZ3zSlcgssm9W/ubMNzs/ngx9GYVVNMwerD3r1+CyxTlYZEWrgqu7K3X2JZ74OUYBwCDCPQ8AENavNGrs2grpMhyW+SdAHOURVAj+40lEriYeBIDPk9LS+6WoSW9NLFIQmNa/0XjOYnoZERh7LtGr9kyg4JU0jI0WM8bCfntUmyp+cFtRygBIooyMjN3ByBgaLu+gPuUYjw33yX90hjKuFuhm8Ht4WpUE3NrnBmmHbq87D7vPLi1+lqlOqpN33fkn7NhxoH1LUFr2ODgvwtMFK9/NoXrlQfBtvUkD9HAqphmgtpPr66xTyrWYO7qjOBXiqQxxbSvWakAsilmcld/Ul7vldhvicAmoWBzr3qJMFnc1RxCmETRpLbe2bAa+TLKvVOYfNj3BY+o2HHj0maUGK15Cu/tlGZzZBsnYWqC7Ba9LiArdmmVqpz1MbcY4sr51NUm4AcsifMZ0DhDS5ZFCES+rRH3hmz9NiVDbhoxDg2QzaI+QhQDvbN4a3BBBzY7gqcZHTUgkfQYsIsXBC7yvkU0PymmN0ueZ0SsqNXFssrY20Hiq/UgHYUHw+8t5wIQweLNyp91wQvAGx5iW/kUEVPk6tIU4VLnrw0wXFp8KrHTLr2zFMik6OZntdVkliPhXyggNelWOitAFhp3gKJBuRmZZs6dQ4oYeR/UTUSzMivjQ3AmvA20I/2qY1rv1uQDqlJUIelLk/9y1cRHtmwFmRf7e27g9qaP3GMY41b3v6c22dad9ra39baitdD7V1u6TSlsyDyKvS+JO+ssalRzIWQh/cfWcYVrHUJ9WKor4NyFSBo9eqMRk+aeOXWvMn2lA2mMo6MkF5mAJylk9FAr5aQ/kZ3QUG/idLvIo2pABLUUsP+TeLvujjmFmc+5nw4Mj//1576OhyxHJO/pyacKXkqC4Rzl8y3sIgoGZGLg255Ws6cOBb7vIy4zJQfFocnRlPHhDw8Gbgohu4sZsWlZYfVzWabpNLv//Mb1PYyHB8SafeRS9VFO8sXfYpNy+4vMBFw3X+kqK8KFMBG12+UYstN3Cfyle5eiISyuDAF1jNof9eL9eAFi9xtzsPg3NmevaEfuA+OOvnXX2xWUQ7PlSbctOVUFEvqCWwU55yOCOc8RHL034nRTS4fLqr1r3U/Pj20L8/dAEnsp174/tWSxYE9QBS1KIdu2GnpCzolBS6SxZlPLLE22fDDOsyxXV6dsW/W0dX2qe8tAz/Wx39uaq+3FHVLN59f/8BEoAjaQ==","eJy9WAmO5SgMvRBIYbHBZynV/a8xfkAIW35VqzUttamfxBgvzwv99fV1GWf8t9G/0SSTjRh36aN113WZupYlejHP07NkjoXGDXWNOZvArrLZ7Mk4F43+9HJity4Gk2I2LGJsyN7YlPVMMkRsVnXK4l02loOyp0RtGSVKUCHhaiokiBTWLTnzzRJDOupSDGBvogvGkoT+QXQrOT8x0kWrWy6zics+jn5LeXga+fgKRjitEg+H2HbUrHpiU196/+sTtnCPbwNrGDQ41Skkt3v0FTmT1Ml+VA0cD9cgKCmEQBoydTpAs3JUQ0OTxggT/ETiCp3VG9eU4mZFFYrt/o61EIBz8VliOzz8Sqjtvw5C112D0Pry9ioHN+4IUYxXN1jya6o49WHQNE3tHMowKlNB6vHQAa10QUXFxS44pUoBTgoKEOv9HUMbL93CaVa+H3h4GvmANFDSLMpx0i+FSjUjNNVtnDNryBfVy011QEQzKDrUk1uxyFotFFyS46rk5hUYK3CeB7PvTqqKqUjyKjbIXSpoKHJFvHN37LhUxynDom7T2ie+ZRk0Yj+pcYAvpSZTqOWun8puftzjkRwhQBEARa50/5IXi1syS17fPR+s0Ms+GAl6qdvns37kffHGyntGxPYpuVNfwdubVr7517p/37l8/TaKaIfuObRRMvzSRmNYtSeNWqa3RmAT3/XFsjZG72oNtZG7ZwK5aQ+JYkaFXrHQGF82ck2FjBSkoJooChtW/IBGgQFZkJD6Ge0VCwkqfskc1IY8Q18Iacz0EjXoEflTSD9EuNUTnRH4pRluEoN8yIb/86hDM+XizaOwfgqpY6fRYEZgVUumWuuV3yaVHvEjJNnOxofwZG+pVoeBbgd5QIGM9xyhAI6HsaXFFQCL+Ld+eorjuzjb9VylbbYspVYLscJYG1TPL1TRWh8JFddfr2UL20A60eW2NA/dCeZ5C1iNCrPW5lOB6lqlurgohdQkNNUwVWeWbc5rnvCzPFhdInYPdfdHnlSDS5VLZK4Kz8IKnbWe9a3qL9dG4pR8WyLf/s40Pg0awxku0Q4MldktXGZzGtEXtSLEyLNldcUIXy4FaXHWS+/oA5g0gk2gMMvHmHAKLO4p7N12xpiQ5w6aHvgcQ/ox2f62h56P/Fc99NQ5f91DI2a7lx7q9HFUnHoRcIUeIwjpfLT2xiIVGNhGLh3hNiJUVY7DTbEI7/MRMII6nJQD9CRRgKlhs7frRloUSi2OlVivF4/cl8BddbDT5OwKLYOepX2+sKk4bL7iHpff4MTdN7Z/c9T5M+YUDDmWtVF6feEfND3oaMXlBer1Z9A2kZUTxEVx2i/MNdZ6pkDtMvXA+E2wpMOFt0SV3dkP/PynwpMcu64QPOz8JLFtgKKbRDurek5+bVGlDd6m4PLhS+P5kCvnnBuy5UFN7304R3KlgH51+aPsbS2MIeKa4+CJj3ADHljvucWqH1AZZ0RXo9LPYI1h98zgXFaMJZo6De8jzS+22TkDD/6BK3N4BoUDNNvKWDBFZaA+FzNNB0ymV2PHZMf4D+FaATvyN2dpXUSWWYfLBb1Yu/jw8IGT+9lnn6D5x7ybA+zYwH4AxSbnby6mpyb71lT787fxJgf//f0ffZkhhA=="]
def read(v):return json.loads(zlib.decompress(base64.b64decode(v)))
def run(f):
 p=list(range(12));i0=p[:]
 for k in (0,1):p[8+k]=10+k;p[10+k]=8+(k^f)
 W=W_from_transfers(i0,i0,p);left=[12*w+6+j for w in range(3) for j in range(2)];right=[12*w+2*i+j for w in range(3) for i in (4,5) for j in range(2)]
 gram=lambda a,b:10 if a==b else 2-int(a//12==b//12)-int(b in W[a])-len(W[a]&W[b])
 pp=[(a,b) for a,b in combinations(right,2) if gram(a,b)>0];lp=list(product(left,right));words=[(o,a,b) for o in left for a,b in pp]
 pri={pair:i for i,pair in enumerate(pp+lp)};rhs=[gram(a,b) for a,b in pp+lp]
 # Automorphisms of the terminal component preserving its physical wing colors up to one common permutation.
 A=[[j in W[i] for j in right] for i in right];G=[]
 for g in permutations(range(3)):
  tg=[[j for j,r in enumerate(right) if r//12==g[l//12]] for l in right]
  def gen(p,used):
   if len(p)==12:yield tuple(p[j] for j in range(12));return
   O=[(len(T),-sum(A[i][j] for j in p),i,T) for i in range(12) if i not in p for T in [[x for x in tg[i] if x not in used and all(A[i][j]==A[x][t] for j,t in p.items())]]]
   _,_,i,T=min(O)
   for x in T:p[i]=x;yield from gen(p,used|{x});del p[i]
  for v in gen({},set()):G.append((g,v))
 assert len({g for g,v in G})==6
 res={(tuple(z[0]),tuple(z[1])):z[2:] for z in read(RES[f])}
 full={(tuple(lt),tuple(t)):(u,gap,lb) for lt,t,u,gap,lb in read(FULL[f])}
 use=set();usefull=set();stat=Counter()
 # Build original full-word orbit universe, keeping exactly the verified necessary gates. Permutations exchange the first three isolated (monochrome) prisms.
 group=[[12*w+(2*h[j//2]+j%2 if j<6 else j) for w in range(3) for j in range(12)] for h in permutations(range(3))]
 ij={};orbs=[]
 for i in range(36):
  for j in range(i,36):
   if (i,j) in ij:continue
   o={tuple(sorted((h[i],h[j]))) for h in group}
   for p0 in o:ij[p0]=len(orbs)
   orbs.append(o)
 baseR=[sum(gram(i,j) for i,j in o) for o in orbs]
 oi={};sites=[]
 for i in range(36):
  if i in oi:continue
  o={h[i] for h in group}
  for x in o:oi[x]=len(sites)
  sites.append(o)
 FW=[];M0=[];M1=[]
 opts=[[12*w+2*i+j for w in range(3) for j in range(2)] for i in range(4)]
 for a in product(*opts):
  if [x//12*2+x%2 for x in a[:3]]!=sorted(x//12*2+x%2 for x in a[:3]):continue
  for i,j in pp:
   v=a+(i,j)
   if any(sum(x//12==c for x in v)!=2 for c in range(3)):continue
   if any(gram(x,y)<=0 for x,y in combinations(v,2)):continue
   if any(len(set(v)&(ns|{x}))>2 for x,ns in enumerate(W)):continue
   FW.append(v);M0.append([ij[tuple(sorted(p))] for p in combinations_with_replacement(v,2)]);M1.append([oi[x] for x in v])
 assert len(FW)==1728
 for lt in [(0,2,5),(0,1,2)]:
  lset={left[i] for i in lt};c4=[sum(j//12==w for j in lset) for w in range(3)];G0=[v for g,v in G if sorted(2*g[j//2]+j%2 for j in lt)==sorted(lt)]
  seen=set()
  for t in combinations(range(12),6):
   if t in seen or any(sum(right[k]//12==w for k in t)!=3-c4[w] for w in range(3)):continue
   seen.update(tuple(sorted(v[i] for i in t)) for v in G0);C={12*w+2*i for w in range(3) for i in range(3)}|lset|{right[k] for k in t}
   key=lt,t;d,mu,bound=projection(W,C);den,k,D=scaled(d,mu);lim=bound*den*den
   if lim<0:stat[lt,'energy']+=1;assert key not in res;continue
   entry=res[key];use.add(key);assert entry[0]==den
   if entry[-1]!='not eliminated':
    _,lbr,scl,u,gap=entry;half=den//2;assert 2*half==den and Q(scl)==100*lim
    def cost(o,a,b):
     z=(D[o]+D[a]+D[b])%half
     return min(z,half-z)**2
    gap0=min(100*cost(o,a,b)-sum(u[pri[p]] for p in ((a,b),(o,a),(o,b))) for o,a,b in words)
    lb0=sum(x*y for x,y in zip(rhs,u))+60*min(gap0,0)
    assert gap0==gap and lb0==lbr and lb0>100*lim;stat[lt,'residue']+=1;assert key not in full;continue
   if key not in full:stat[lt,'not eliminated']+=1;continue
   usefull.add(key);u,mx,lbr=full[key];h=[int(i in C) for i in range(36)];ns=[6-3*h[i]-sum(h[j] for j in W[i]) for i in range(36)];rhs2=baseR+[sum(h[i] for i in o) for o in sites]+[sum(ns[i] for i in o) for o in sites];assert len(u)==len(rhs2)
   A0=len(orbs);L=len(sites);max0=-10**9
   for word,inds,li in zip(FW,M0,M1):
    shared=sum(h[x] for x in word);v0=sum(u[k] for k in inds);max0=max(max0,v0)
    if shared==6:max0=max(max0,v0+sum(u[A0+j] for j in li))
    if shared<=3:max0=max(max0,v0+sum(u[A0+L+j] for j in li))
   lb0=sum(x*y for x,y in zip(rhs2,u));assert max0==mx and lb0==lbr and lb0>60*max(mx,0);stat[lt,'3/18/39']+=1
 assert use==set(res) and usefull==set(full)
 print('twist',f, {t:[stat[t,k] for k in ('energy','residue','3/18/39','not eliminated')] for t in [(0,2,5),(0,1,2)]})
 return stat
if __name__=='__main__':
 s0=run(0);s1=run(1);assert [sum(s[t,k] for s in (s0,s1) for t in ((0,2,5),(0,1,2))) for k in ('energy','residue','3/18/39','not eliminated')]==[85,5,6,25]
```
