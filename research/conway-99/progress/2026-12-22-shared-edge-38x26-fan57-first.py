r"""
# First fully covered pair of root fans in shared-edge template 57
## Scope and coordinate source
This strengthens the terminal rank-38 seven-selected-type case with 018, 026, 024, 228 and 230 absent. It is not an exclusion of representative 57. Hosted triangle cuv carries two distinct marked 121 edges cu, cv; orient their doubled centered fields P, R to have inner product 8 and agree at both common dark sites x (+2), y (−2), which are adjacent. Let w be the third point on xy. The public 26-site enumeration, commit 43d18faf248fa07824144e72ece13a39b8d5115f, fixes the coordinates (c=0,u=1,v=2; 14 tips, 84 nonmate tip pairs). In its lexicographic list of survivors, our zero-based #57 is t=0, ii=1591, phase=15, w=87. The included source embeds the field-coordinate generator, no historical runtime files are needed. The four transformed unit 236 fields and both orthogonal signed 028 fields used as local consistency follow from public commits 559a929171448721c2ce5aca0787e6e7f31ba8eb and 45b3b60d0d0f392d86f50e8895972d6ad6eb255c.
## Statement
The specified #57 has 23 admissible 14-neighbor masks at x and 23 at y after the elementary fixed-site codegree tests; 481 ordered pairs meet only at w. In the original site numbering, for (N(x),N(y)) equal to hexadecimal bitmasks (0xb04840040000c402800050, 0x8c90010005002205000028), none of its four 26-site adjacency boards extends. These are the lexicographically first compatible pair. All internal matching and cross-matching options are included. No conclusion here for the other 480 pairs or other representatives.
## Necessary board and star constraints
Use A²+A=12I+2J. A 26-board S is the full closed c-neighborhood, its ten distinct dark sites and w. The two private sets of four darks give only 16 unspecified cross-edges; enumerate all subsets after discarding individually impossible edges by codegree. The two marked C6 adjacencies, the root tickets, and w's adjacencies among darks are fixed. Require complete-board common-neighbor counts not to exceed their final values, the integral field neighbor-sum rule d_−−d_+=4f+2q and marked positive-shore restrictions. For the first 4 charge-one, norm-21 fields all positives are in S, so d_+ is already exact. For other fields the code's test d_−≤d_++4f+2q on S uses that the full positive shore of true 236 basic f=D−W and of the auxiliary (D±(P−R))/2 is contained in S: their candidate positives are the two primary roots, the two common darks, the private old darks, or c-tips. Both 028 fields have no signed support component larger than P3. Negative-shore tests apply by sign symmetry. A neutral 028 triangle gives a translated charge-3 norm below 33; a connected four-set having at least 3 edges either gives a norm below the charge-4 floor, or gives cost 46 with at least two positive leaf coordinates, impossible since a charge-4 field sums to −44. The auxiliary q1/29 positive set is a matching or isolates in the absence of a genuine 228: translation on a positive P3 yields a q2/28 field, necessarily unit. The basic 236 includes only matching/isolates by its explicit signs; each of the two other 236 fields allows P3, but no longer component: translation on four connected positives gives a charge-2 field of norm at most 22, impossible with the required positive leaves when equal. A triangle gives q1 cost below 21. These are necessary tests, not sufficiency.
## 38-site consistency
Let X=N(x) minus {y,w}, Y=N(y) minus {x,w}. Each has size 12. The induced graph on X (respectively Y) is a perfect matching. The X–Y graph is a perfect matching: each vertex in X is a nonneighbor of y and already has x as one common neighbor; w is not available by λ=1. Let C be the old c-star together with {x,y,w} and X∪Y (38 different sites). Write A_C=G0+Z with the unknown X,Y block [[M,Π],[Πᵀ,N]], clearing its entries from G0. For a literal graph M,N are fixed-point-free symmetric permutation matrices and Π a permutation. Z² has diagonal blocks 2I and off-diagonal block MΠ+ΠN. These two composed permutations are represented by path indicators with their correct marginal sums, keeping all possibilities. All other terms in A_C²+A_C are linear. Code propagates only forced incidences from prescribed stars, positive/negative degree counts and SRG codegrees (actual edges must lie between each lower and upper mask).
Each of 61 external named sites, being a nonneighbor of x and y, has one two-tip ticket on each star, including or excluding w consistently. The 11 old-c sites outside the private wings each consume their two-tip tickets. For each remaining 67 x-ticket types (likewise y) total exterior use plus the appropriate internal-mate indicator equals one. A nonmate at the root has one external common neighbor; a mate already uses the root as its only common neighbor and has none. Every named site has its fixed two c-parents and chooses exactly one joint allowed mask on C. The common-neighbor equation for each pair within C is the Gram of these 61 columns equal to 12I+2J−A_C−A_C². Field identities on full coordinates are imposed at every applicable row. For each original doubled center the number of opposite dark neighbors at a nonzero coordinate is its absolute value, no same dark neighbors; outside its root's private support, an inactive far coordinate sees at most two dark sites. These are the established 121 C6 and exceptional-witness rules, not an integer-feasibility conclusion.
## Joining boards, not separate feasibility
For each of the four complete S, repeat the SRG Gram identity with its 73 named outside sites, all consistent two-c-tip masks, known signed-field incidences and no pre-used codegrees. On the intersection C∩S of 22 sites, equalize the full marginal of each outside site's neighbor mask between the 26- and 38-side descriptions (not just its degree). Sites in S minus C, four in number, have their projection already fixed by the 26-board. For sites in C minus S, the corresponding entries agree with C's literal unknown matchings and with the S minus C outside incidences. All of these requirements hold simultaneously for indicator variables from any actual graph. Therefore infeasibility even for [0,1] variables excludes every completion associated with the fan and board.
## Independent replay
Requires Python 3, NumPy and SciPy sparse matrices only; no optimizer, LP solver, download or other source. Run OPENBLAS_NUM_THREADS=1 python verify.py. No file is written. The fixed zlib-encoded little-endian vectors are integer row multipliers y for bounded equalities Av=b. Each replay regenerates A, lower and upper bounds, checks all numerical storage is integral, verifies bounded arithmetic, and computes y·b > sum_j max((yA)_j l_j,(yA)_j u_j). Expected in board order: 57317>50593, 60846>54029, 63390>58182, 68145>58294. Row count 2,687 for each; column counts 23,372 / 23,084 / 23,076 / 22,740. Local no-solver replay passed all four. LP floating point was used only to find the multipliers. No broader count from this one exact certificate is warranted.
Independent complete no-optimizer replay regenerated all four 2,687-row charts, then matched all four strict integer bound pairs and exact column counts. This is one fan pair of 481 in representative 57 only.

"""
import sys,time,itertools as it,numpy as np,collections as co
import types,base64,zlib,hashlib,json
C=types.ModuleType('numbering');exec("import numpy as np\nimport itertools as it,collections,sys\nU=range(14);S=[(a,b)for a,b in it.combinations(U,2)if a//2!=b//2];PI={e:i+15 for i,e in enumerate(S)}\ndef match(t):\n if not t:yield ();return\n for j in range(1,len(t)):\n  for p in match(t[1:j]+t[j+1:]):yield((t[0],t[j]),)+p\ndef make(u,flags,m,n):\n # flags[h]=sign at tip 2h. Zero on active axis.\n H=u//2;J=[h for h in range(7)if h!=H];c=[0]*99;T=[2*h for h in J];s=[0]*14\n for h in J:s[2*h]=flags[h];s[2*h+1]=-flags[h]\n c[1:15]=s\n pin=lambda a,b:PI[min(a,b),max(a,b)]\n for t in U:\n  if t//2!=H:c[pin(u,t)]=-s[t]\n for k,M in ((1,m),(-1,n)):\n  for a,b in M:\n   ta=2*a+int(flags[a]!=k);tb=2*b+int(flags[b]!=k)\n   c[pin(ta,tb)]=-2*k\n return tuple(c)\ndef fields(u):\n J=[h for h in range(7)if h!=u//2];mats=list(match(J));assert len(mats)==15\n for sgn in it.product((1,-1),repeat=5):\n  flags=[0]*7\n  for h,s in zip(J,(1,)+sgn):flags[h]=s\n  for m,n in it.product(mats,repeat=2):yield make(u,flags,m,n),(u,tuple(flags),m,n)\ndef first(t):\n flags=(0,1,1,1,1,1,1);m=((1,2),(3,4),(5,6));n=[m,((1,2),(3,5),(4,6)),((1,3),(2,5),(4,6))][t]\n return make(0,flags,m,n),(0,flags,m,n)\ndef gram(c,d):return sum(a*b for a,b in zip(c,d))\nTT=np.array(S)\ndef to(x): return np.array(x,dtype=np.int16)\ndef delta(t):\n a=np.zeros(99,dtype=np.int16);a[t+1]=3;a[0]=-1;a[1+(t^1)]=-1\n a[15:]=-((TT[:,0]==t)|(TT[:,1]==t)).astype(np.int16)\n return a\ndc=np.array([3]+[-1]*14+[0]*84,dtype=np.int16);du=[delta(t)for t in U]\ndef forcedDark(X,Y):\n n=99\n # Known star edges and nonedges; outside unspecified. Packed mandated edges among first 15 and others.\n ne=[0]*99;fixed=[0]*99\n for i in range(15):\n  nb=([j+1 for j in U] if i==0 else [0,1+((i-1)^1)]+[PI[e]for e in S if i-1 in e])\n  for j in nb:ne[i]|=1<<j;ne[j]|=1<<i\n  fixed[i]=(1<<99)-1\n for i in range(15,99):fixed[i]=(1<<15)-1\n def msk(x):return sum(1<<int(i)for i in np.flatnonzero(x))\n def opt(x):\n  a=list(map(int,np.flatnonzero(x==2)));b=list(map(int,np.flatnonzero(x==-2)))\n  out=[]\n  for p in it.permutations(b):\n   out.append([(i,j,int(j!=p[k]))for k,i in enumerate(a)for j in b]+[(i,j,0)for c in(a,b)for i,j in it.combinations(c,2)])\n  return out\n return ne,fixed,opt(X),opt(Y)\n\n",C.__dict__)
from scipy.sparse import coo_matrix, hstack, eye
RAYS=["eJztWnu8jlUWft/vuJQw5edSGNKJlHsSQrroGJR7gwqlSOM+ddwrlKGkXHNpEiUjEhHHJSWlpAnJPckl033cx6XzfW/Pc/bzzre/93sPh5qZf+b8zvqtvddee+21115777XX+810HefbFMcpkWLwpZmeZ+OfY54XpBH7ZUJzyKgKuMIztA7RRP77xNdd9CJevP1Wx3FujTjOSrV9GE2U/VTE9LP7+LiWZ3iHAMdihr4U9dkolxfPx258XrZcQiU3XrZlB6FlSJtdZ3lpxJSvkszSbiLf417i+CwXEP7a0o+wJxYvD3SSdWe5J+TtQTm36izfHjHlXBbN77cfbb2hU2vpOTOabI9VkeS523NYZdlrCvR6P5LME9ST0DSWbNfGkvVnx+AOklXf4k3Vmud243KXoHyZZasM1Ft6ifJLg06+G1SviTFaWH68juNbfUag3MXJfu6Ew9Lr0kjiWtlz3m+tcXPpXEPrt9UL96233GT7jZWc/QG7TcLYtcD/OaBtiO/m1xi+X3dFfXTM+NA2tLM+CfUTkDMB+A7wsL2bxlsvG3VHfQf84zT4Nlt7uT3kvof6YuBPgavTp4Bng38v+mIY5wBwD/V5XPpPB/3von0j2mHXyfp72bLljWh7XHLmol4Z5bLie9Hiu51zAuQG/VXUH0GZ+20xxqgPfL9n5voD6vz7Cu1tUC6meVZHuSrXETgq2oGQtekM+c2A7wVuHtijK9H/KtCKAsoBKkLOwxj7YtDLqP+VqLcCLgXMve7v85/Buxp808XHsaGidx1oy8E7XPRyrvGPMoBeWtPm4OGcyqreSXiA1qO+/Pgo6OvN9L21gGWArWifinaej71QH4M6/p0x8ukS6NMXbRsjRp/7UaePcN3zAh+R7Cpo6w+ew6gfQdtrgAvQoTHq+bWPxwIOod5Uc+nimXXjWqYBL0f9C+g8VfujN+o76XOQNQ7tF8fMOo0B/gw8NwOmod4afCvVx/epT4CvsM5J+uYE6boT+tQB3hYz9n0U9Nbi7RQ158QfgBcAtwO9lWxRHvU2qM8HLu+Ye+lVyOiPcltACvh2o76U60WbURedO/RpysOwThPJ4xrOh+7cC68DZ4DWDP2uNu6dxdNa+6+SLy/EJ7M7oxaAPwX92vIcAm6H8dZh7DWAL1EuBKgIKIL6WkA+2kV3QGFh/9wZAX0uAC0P4F+AzZA3FTAE5UVoa8c9Dt4mMXNXUW41tA0FXKI5HAeNcKFrfLIj4FnX+GU9QA/rPuf4N6HfJI0/WuPnBZwIjL9Q4z/sGSD/G9KfPkCbn0b9JHAdwI2O2UcrAVsAK+QXI1FegD68Y17X2TsW+D3UP4T8DMl+HvyVUd7N9Qb8xDiHPgPoL1o5rXFB0GiPwsANdc6lWn65RnfCCvAXRnshgEvZgDmAsai/DZ7OKE+WnuMccydW1xjdZbdi4CvGs1wyGScRJvNsRp+jgFTURwI+0xnB+5p348fAmV7yfR2881hehjH6yh47rfvoashoJB1zaY6nZO+6gAo8E8Czkeey+Lj+vq2JD+ksZ19XPJNC7sngPTs3Gj+Hbf0/gYxMnsuSkRf1XtY+Oom2ioCWgKGiVU0xsVq61nsQ8HzgHTFzNvFsXKgxPMkdD/4xKI8HTxPReD49gfIwQB/eG+ApCjiNemW0bwZtHuTMs/S9Q/ZMcRLt/hbjBbWlQ/91kFFa+vk60C8IL3uGNxNQQbSd4vHjM3u9CQW9uL0pk3fA77h2slU14Z+AV/N8d0wsQdpwtaWh3wT1b4D21fLPjyJm/0XFl19jevJx8vjnXRHovJ3nkGf2/xzRX8KYFUCrBigG2lbAx7Qf73L6NMoPyD4dgdO57lFzr5L2pvZECdnz/piJQXkmp1lx4CLGC4p//LfEEsjfzngF7QtBY+zYAfA9+r4kubm0n/IBN5C8itpbWb5gjXGL9OQe7wjIw3hV4+aXjSLivxX1EcAFeDeCtgr17zE2/YzxEHV5zfKfJrG4LXNrnEVq598Ezb8bz13ekaA3hWx/v9YAfWzU2I/rexLAd0JUsui/FVBm7Fxed1/WOSY7D3ITz48K6jdA74xxnCf6XBPYv5w346Si4H8I5fmyQ021T0T9Ockuqb3ux5JHUC4lPRgHt5fffQv8pHg2cXyNVx3lPKC/BDn9FHf9iX4FWiPJYVzNfT4XvLtB491xIWMlwNe8x7RuWTE2cKOYOR+qamzepbdZb7Y0q3xK9yR9/wh0eBR4uPbeAJ4voDGW5xuZ8WBZ0BZD3neuiTtrgcZ98o328kWgX+Ka8Rqgb5VIPGZpbI3LMf3Yw/cR0hiDHEO/49ZZbp+lhDcBGeBZK3kPaW+kCneQ/qMiievvlxmndZGPfBJynjvqX1htxAu85DOd+6ko6KWA6wlfKpzlR9qHGzS/ner7e8vfeKbQzoWk694UEwPv4zmh8bdDTh/MlbRH1Mb790XrfbvfslND9HvSeuuF3UXZvRGJhwTe3ktD7t0gLqI9Mgc69de61LfeZo1l036xcD2CMstZfE/wrpAt7P5haxt2LxNaRBLHm2XdU0EdsmIlrcdSxoXAI2LJPNVFaxuIVXacISfVMJZod//d7ecZ/LZc1hrsFV4mWmaILllzsezN98DREP/nW2hVJFmvK53kNbXxC5ad3oAM1+r7NuC2SPZruV59rwvkmHy4MxAvBeEGa+wweNA1Maj/TphtyfvMsuOnXqLts1ujoA8FIdgnLWQ97PrTFr045tIbMEtvwE+lH99cj3nmnbkL8rryHYT24vLbqeAZIzvcJHn70NbNMfHTu7DBDMuHinO+sbgOjIcLodzATZ4Tedahb8OIOWv8N/JUz9wjtVGum2neBcxJMI/AeOkx4OvRNsNNXnv6LOMyvlkmAi+UjR5UnHMB+r/AfEqKicWbyXeZNzkiX2oluT9K7lE3EVqDflTvOPIFsb+GG6Imhiztxt+yPixB+zHX5AkGRQxmvYdkMI9YE/3fUb2Hlddi7uUhtA+GzsdkE1v2j9IvTO+z6exIX+pN/VmPhJxVvr6+/j1Ut3We4iTrTh7qTf05j4jke4E9QrgW9APg/54xIZjeAMxC/VnQ26D9B8+868P2zDboMVdr78v38SL5/gchezDrrJJPNHXC335BP74NUN1JtKPv22c6P/6XsDmw7iw/ENA3bK5h9981gbaa3n9vHv+HcOC3oXw6z3ZiXXryfLP2MteKeaAOKO8XbbXWj++FohZfJ5XTQe+is32iZ97fzzmJd2q9wH4Zrb3WV/j5QIx3Nn/LKZSRP8/PAe/5jpM3JF6YHTt3Oeei1wP/wb3U7Rx0L+bG16uJY749ZrXpzk4FbWSKya/5fJmW7k8xTwE631eXq8+9wO8DfyM/XUO/k38xv11E+Yd9ITHeuUCVQOxx01nivl/rizldsz2WHpsB6SHj/xZ7JNgnkgP9znf+9KnlOeBrhbnzG80rzBmgfjH8oxXPI/nZOH1/aI/2DxivQedygJtBH+rG41fmtw7FTD58iHznPq03ffJFnV3Xor0ryhfFDD9zMScBc0C/E/XvxMf8cwHJ/ifGO5VpzlLmaKnDCJQro1wnEHvyHPDzQ4wrNspnL5NcfvMaiP785sBvWX4ubkrEfCPz5TCXNRnlLaAthzy+UZhn+tYz8eu/fUd7dypouwDTPPPN92n3/P3lb7FEv/tHCE9DzYvvLubIprkmF3sv+k5Auadj7M/+5TX3x6TrO4A1zDk4JndKnhpR813lfcBergnqzGEyN8lvd9cDSmJudwOY32ZujmdCH5T5PbC25rsbeLYV0/D+Yu56nnXP9NK67gN+BvJ/Anyp73XkyQv+ZzwzBt9WfCsdtOZem9+NQBsM/uWAK/hekszP+Z1H9uN3Gn+t7nHNdzHOsQdzqiFnD/t0VK79EHNevyJu9Ofa1trjfq7Jr/tvZq7lJrS1x3i7AKlat86AI9D1Pug6DLgUePIDb1FcPA28g9C/Gvml6z2AOzXmAY4hu7cHrarkrouab2nzIGsw33Po25nfsQAzoMsGz+whfoebEjjz10bjuVxChtqbyM5b+J5A/3TUKbf5edgwLM7Pbv+kafzRETNWXeCuavN/m7KIukXM3tzmmJxPA9A3gZZhxUEtrXt4LN/VKl8k+vSoyfePgpxmsiXviy9Q7gf6XcDM1YPdm4n6mygUjJmYiH5aTeu/CeWNoE9B+RHZLSOwb+o55pvCmfIQZ7NdthDww9GyIW3ZiOc69QbP2sCe4+8V+L3suPbcYNmO30fulk+s4NtT8hYAj9eeG6p9HKbvX1wz1wqR8D1HP2+OvgOtvNW7GLPnWeIme467Qu5a27f8PP58S0ffLpXQ/lfA5ZBxi/Qbr7GZ75wN7O/ZtBzENFl7PodresLK8S7K5l3Ic3g1c0X8DiOfqWzdP6cgYwhozKNNkyzOp436p9E24ufvLl7BHAZA1hNqX/Yb+R7b02WfooF8Z6WU+D7+teMEf8+1Optc+FGtYUnNvRPG3gveFtabi7/JIOQC70TwMQeXJ8WseR3rnubvihgrHIyaXBtp/CbUT7k5ny8VtGEqz0Qb/eCgtR9PSKcfMc5HoDPn0h/1UbG4P9wh2+1x4+cXv7PfqHnxzmks3XJZc2Z9OnNy4P2jdCoJ+n7LJsP8PYdxvgLPDvAXkH3KqK2TfJK5yqs595CcC4H5x7vUh7+J227twVOaz3DP5Kmei5lvV/b6/AJJvqz7","eJztWnu0TtUW33uf3K6ip2QgKamOQ0h1ha484pSE9FINOqEUSV6py+F0jiRH6OHUzUUeKaKuR0iKSHmU4koPRZL0GHV7iPR9e9/fz/rtvnX22d/h0r3j/nG/MeaYa80151xzzbXmWnOv9RW6jrM3EQSVACOSQbArw3EIrIflg6kThorGtttjeKarfqsfBJ2s9v4RWcIDXkquAeza7afaqzsGvyh8NsZwmyV/jcVr2xtnsw2VoWewl77dhs+ceHpOEASdA9PPSq+4DS9Z/l2M8imuaV+A8jNJY98YyPaO2EB6Ieg9vOK+3wEYCXof0D+z6Hmg9Qdtu0X7FT65H/SRMboJTVG+1k3Rm1qytSHTOeJDJzK2Isn+DfjliO4f3RTvaNgwQvUOKL+G8lmAhX7x+Y/6daJ8yrlfJB7CIOl6yCsuSz9WShRfByF+w/LBdsfMU9xc2vqIVyZT9V/dkuv7LOg5WXO8R2tzEPCDB1h3f5bt5SVTDzrui7F7hp8ad0gbF6R4Eup7snyZC72PwM6uqD8jHnThbED9ddSroD0f0AU8MyFbE201gT/SOB9AfQv0L3Sd/b8doBdCrp4VJ/ttQdtc8OWgPtZP2ZZAeRH46lpz4StuboSOimivjbaToHcs6o8wJsBXoPH9EfUCyH8B3J/zBN6Lgaejnp80fIOBy2nc49D2NspXgO8N4Luh8yjI7wFMDlJzUBCuYfR/j3y+KGYNkM45/Qt0XQ3cQX4ZB7mHgIegvgP464TBrDN2G6M80DM+o55uronV8bChOsoDUJ4DHZfS76D97Bh8q2LoDNRnqf8W5IfepsCvAg+F3JPy5+2oTwauKMz+K4LvKq4hzdkd0NMR5T7AHwA/D1o+ypdCT3vU3wb2hPsAv4Y2+rgD8CcYwyjOKejDgTdRB9o+AOYe+6hiIBP4XODHZX9L9cHy8/J7H9j2vXw8xdpnfpGPFkEf9477oKex8Czg+dyXxDPGioV50JcNeBVyH4D2nG/qj8o3oe9Z3qh5ew/1/CAVP+1Q5lzU4XoGvh14LuQC2Hk59GVpfK2sc2Yp7YfcSuCpqPcPTF/Z6qMtZO9IGnw6dNxp9TdQPLWEtwH/CXyTUL4kmeKrmozfA9MBeZehr2rQ9TP6Wwa7lsOm1Si3AqxDfTzae4A2HPWNqPdTnFYQfh9wJtqGoe8+oG0Avh54NqAK6EdD9iHQzocsobub6rs7eK4FT1u076M+wFpAG2LI8Wy7De3HAhag/g7qT6F8ieTX+WYeGeM9QH8FcD/Kx6KPHK5NwDLPrKudGjN/TSBT0dr3CedoPIPQRy7KR0NXJ0BjwArINAftB+gbCVihufFAq6q4y5d8jvQewbOVcw/eZ9F2BuR+gO51PGMBNVGvC3p3lDtqfX8LPVPof9C/svbsLJUZzzlo/wbQEPLTAJMh24D7KOS5trjnhXkOYYX29Aek4zy1vYd+aV8d4Dlas3sh+y7qgwKzZhtI9jTIzEfbEt/M8TiOK82aelbrb1aanLAydB+p2L4Tes8FLEa9ALi8a86UtdyzPLOf7LLmLRN9X6RxfKNxvCQb27slbRkD2iTgwqBkTFC2ufTnge9hwOuaB+ZLEyDzJWg9pZfxzVyhgXi+l+we8HFPeRh2tJYtzCk3uOZMY72M8Mng9bR2PpI8z87BgCNck0ctZU6DPs5T+yeAXpxfjftux/iIbXWtM7wF2stY5+UQ1+y/Q6FrPdpOl93beK4DtqL8NOMa9Jpq+wL1G6BjsfRe7Zs1Xls6GesdrXxruW/OtBXMMyHbQnOyV3ZwD/lR/JWFtwEPAV5o7VXEBVY8dndSa2agRd9plcuAZ6980ivM65kDO+ZsuMw1MTIPMrXlS+7jZcTbTrLcg/6pdu6F1RXnrD+Gch6gA89t8EyUzecAfyVbCoWZ8xSB/i1ki8B/E6ApaGtA+yGyL3Osz0uunzXWY6zx5ap8EnBX4FO5r2F83CNe1flS1jUxxLhhnL/nmpy0HWjb1BdzZO7dAzUnN8KW+soxJqM8AvTzUX5fc85z8GXIvAh93dB+l2wrC3pV0BoyD2Suh/J6lBe4qfXIfWIAdG8FPAj+nco1wjGFZ+t60b6T7vqoXwMdrPP7gDlCFysfbBGeb9YePQn6T5C+QGurEWh3ZZhzJuzzuMDsgb0gs0D0AsasFStXaOzlrHhakJHS0RdyzOM451zznHPuKZtIB2wB7yTYMoj5onyxTXlvDWttDeB5AX3TEqm+X7H3eevMX+obf90EHVsBqwEXoF7FNXYUJo0d14JvPOgvQeYJ1HtDx0SeH6A1A+b3z+WAbsrrilCuBt41ydRYHWsN9rbyn5BeT34rD9lVkhuuObxf+HX0xf2N55sP/vKwhblxP57vzOOs7x6e+czbdgPnJ8x5dTXwWdZaqam+nwQfv/HXRnMbzfkwzdltqDdS+Rrw1UXfVzI/Uhy1AT5F8svC/V+4AvqqDpxp6bdzg/qAmaBNgA1zgLdAVzZkKmBMl8tf9AO/pYeFOZr0bGab9JwH+Lu159n9xJ2VlSK8B1vefw7DH/tg2+PyU0P4ZgLKO638q58VY7l+fL/UEcZFw8g5yvYZkX7TjS1qa5ztc2VDV/i3k1tS3gZ+b/K7bU+yOJ0Q0p5IFpc9yk+vL2zryTXplPT9SMXmOiuvuUPlRMSGOD/kSv8j0D3bKTlfp/nx6yKqM2ybIH3fW33zrmaXta/tTnOXEfVreG7H8cyI2DHJ6u8eP/2Yw7LL/NctOZ5j0sxF3Lq325/R+j1RNn/hxsdKaX48MTK/ZTQmfqteCLv6ATPv3+qbXLh/0uyh+/cMyO5GfaNioZVTsn/uD7Nds0+UAy7LnATlGcx1lWe2dM3dB3mOR/lMJ97Wz0HnN0Zn4BfA2xflUeDfiTq/NWoJL4GuB9GW7ZlvOH5HvBITg29iTJkZ5iyoCPypcvDPMSbmna31rZUEtLbu6ny0T5GN72g+fa3Zm5U/hpjfCpvB20E+I/42abC9PrpB/g/g83Q2vSFbG1m5vK2b30FPR3wUFyNc98xlc7mvq8++1tl6M+cT+lahPcSN1c471SuFK1k41O3IXtpN+5tILrDGRvujPqHdWf6Bbae9tJv27w6K8/S1+mgJvXNg20re6yQNMA+8GXIucA3Q26I8T/NYPRKD/PbcKntoow0txbs+Jm5tW5lb7U2WjLcVVkxmgKfQ2jMWuyXPiv9FWKp5q6O7mCUx+9WayB1CT+0FH4tvsRXTMxUrrUtZA/+H/x6U1b0zy720v/I9aZR1NrzPb2jrm4B8GzTHEy2+Dz1z/805PkP8vDMdze8D8GVnpO41Q2imWG4WOaPtb990Z+PvDR+6/7l+uqbZQw63nxHaU7KCA/Meaj9tY2L13TT9bbHyN75VdBHfPNB6ZJjzne3fWXwX6Ds8tDHhmfeqn7yS62UoxrsT0Ex6dkj/cPh3Xyn52+8FtdH3qt+hn028343J2aMwld+sVn+8kxkWyTfj7DgUu0ZHcq8WB2HfvwvzrT5WHgR/LqAKxnI2bPmHxvWka+5YWG6O8seys1t4FyW+NuDhdybvtYqA74XfxoJ3DMrc4/bJj8ehvBp6rkNbE+i4wTHn01vw/TTf5MPNA6OX72G70H4aeJmudQHmPdtzgLrKAS7wUzbstcb7lvaAUYCusr+a5ukFtTGvXoXyRPQzUDlCQ+laa81td0tvDvqbS3v49pAwd66/rVfFB+9ebwGdbwzlnMPfU+11V+0A6yQ7YXJlvk/ynoNvpl/rHWS/jzxz/8M7A67t9uCZxlyU+Ty/gcFzHfBFXuq96yvGBu8hALMgcxnGWQf0k5T3k2dRYN79jnLNvRRtOdMzb6eh7YNR/tmLz8OOhN6l0LEcPG9G4qy/7qNY7s07Tq2l0dB1qu7u2oC3CP2+DGik9paQyUR9E3iKrDfgR4HXiM45DO9Kcix7buFbqvL5093Dyxvj9o1hpayDLMVXVmgX+Ph28ivGczbonyZT8VVRcZCntZf0THydrJygMufVN3v4QsXXVeLN55sg6L1AvxBl5hJhfDWT3mw/ZUOBvWdlpOJrgNZAfdEyNeeFwEn5feAh+nCJV1ImXR4/XZh3jfcpNkMfTtc42skvvC+3Y7MV8JfWd9cMK66nWDbwzqQG5Bg3Hzrm27idtaZroXwX6DxPRyXNewTjhm8QeaAvB32q+PlGXQ/t3Dur8t1AfXLvOsL6Dh7imbvgd73SfXj8Ifg36stqli95z8MzmG+//FZfBhrfrBhz18HumZ65C70wSOUtC7j/BOa9ZYI15z+Cdz7fHUE7nnEp/vGcE/mdPjvaM29Pf5UPbVt7QiYDtExAq0hMdYm5y4iLQcLgA8RoBc1DnnX2h+8wtJfvPNxX6qnPXOFm3J9RXqN58g9g08HuGyH0sXKzJhHfhLx8D6qPfh9D+Tmt71stPbyj5hsOz80wNi9GvYL0rdY+zjLfcX5BPc+ax/al5Nal2b40SN/eOCheHx/x+eH68BYn5beRae4Aj1NfSb33niDfdLLOr83Mk/mGzXd/1JnrjAHfT+Dn+9dY3qsBrnfNf6oc9VvFMf+3qgQYwnlRX7wD3Oybtct7zRm8DwPeDv2zk+ac3Yi27b65O+G9IN9A+gH4rce7uX3yHf8zcYP08p52t8bJO+b14plqrRnW+bbXMWHu597UWm0e43PmgCvQvkxvMXYb3+ouAdSi34DnJcybF/eAp8CbhT5rBOa/Dfy/E/OGOoni3zk1pHNOYPLAzklzr0Eav0HuBf4XbH/M+Q==","eJztWmm0VMURvneGaAISZItKSEQJoEE5BhDy5CU8AxGIQECUqCQQiMITFCRgBKI8H4so+jyCIouKyBpBZVHwyCYECS5gUBGeBxckHIkCihEEdWZuvo/+2tv3zgyLYI4/MufUqb7VVdXVVdXddfvO6akgOMnzvO2+590OfDqe/50M8Zp0FBP6os/2E4ozQdAOshMzhjYzHdUxKOF5HwCKRK/iGzn23xIEQakfyq5MG90Nwf8pYBlos0H7riNzc8LgieItgI7JmXDMTzPR8W2bMDwI+wiDpDflR/m/wHyu9qKy5N0YZOsmbwPxWijLY0OPmD2VMIcKGdN27SHUd+bs0qljSiK0+/6Yv1MOL2l1hUfIxubif0w8Rcmo7R0S0edDMQWtf8xHFvr70ec+sfGfwvzmO3OpiPakhAE+94I9kxJRv9j2fQ49HsvPHJ0DgNeB9/xYHFx9hFaiXSrZpxXPG/3sObvyLpD+RDps35QJ9b/s6DmouJFvT5DtN0Jd2PwA5B+SLzpqjK2A9bEccvE14K+qOM7Tuh2s5znpqK889Q8F7gyda5MGk/4r8H4EGz9GexForYAbwtZzwMN1RrwStAFo3625rYPMm3g+ABgDGdLt7xM8t1ffHPHx11fzHyDbPDxfiTbtuBztNHAfPBeAvzXwUrC8AZvbQneRH537bzXeecDkWwEgH+XJS/lVgfEjn2vIj89LB/m7A0pBp47uwrniY8H60EIhaDaniWsBMprrVuB7gKvCBq5T4kXOGl+FPvq8HO2dwmeAp0EmytdZ64aYPqe/5mvuSflkpzDlOX/ycf6XBMaXtK9AdhU5cyzUnOzcaL/r1xLAe5IrUG4W+aEMY9YKdO7TxH8ITFxsnGYDH9TzK4rbe0ewp5X6iV17SKM/qzGnFEsbD5sTTTUWc65ZxpxpY2DTNMg0wvNraG/2onEcLF2DtRaGKTfresaeFtJPTHvGpg0f/Ux7Wjhry/qJ+U7MddDRM8+HdEC+CmzonDR4pHKQfA+lo/sL83N7nv0i3x71F+h5TLnzvnK/B8bcifGfhz6uL67xtYB6oL0LPEvzfUrjz5PcEOA/ch+AzE+g4w1ABzw/65mz4mPf7AGU3az4zAWuD73MR2LGagr3EDwvgL7pwEOY66CPB66psRZATzfZ3QU6/gGoA+B5vwn0DcDDIbMftJ7Kl4kJM35N+ShIGR0d0N9ecmf4R9axSuN+38mJXdLJ+TBmnA9xA8B87oH0IeSeAS4D7AF9DnAF5VAP5ebnXrhmrG0zgWnPwIypZw5nm7WndzrcC4p9k5v1AMca6wraQ8hLbOdey8vOpxpe9rkXP4PTmZDeTvw/YPxAH4f2WNjVwjNnyploz4J9V2j98azu6JuzukBntl3ntg6M5zfxK+qb5WX3EQ6kTW1xrfqna09oivGXg8Ya8VU8rwGeAvgc9KeBy7TPkpf4b4lwX1yUyB7Lzp3QTmMd7dw574qaR4EzTnwu89THeF+YjMab9CPF257TFq9y4uWO+aj2rnHQeyPw6sDsI3uB14vG9XGDH7WR+CynPioKTK1DfIdycpzyjWf0UD/kte2+6O+YMOuDz7/ww/rwSOtjoWSCIIzFh9qfFjrx6QyZyeBnDUp6ZcANGof72SeQvw7tRs7ZtV/jdJfdlwLfCR2XaV3G/VopHdby6/zo2cQf63OOXQJcSX3j8TxTdg507P0ReP4Omy4CbbbobwVm32D7bMlzDVSWj9y4LlfekN5SdhVrbtN4BqI9AbK90N+W5wx4WqI9AX29AcWQnwHcXfs5f8WMk3Q8lw7rCv7eguytzjlerDOSfkulTI1OuTXoK0XfQPSthAzXKud9PmBIjvrW4vvk63GeeV/gvP/qG9wKdtb0w5q/oWRIf8g3udBK62Up6HXFd6x754YgO+b2na1CrB4p0zlg3/8Was8n7W3I8sy1drTU+LdI9n1g1vzMt1HAI3huoP04a1vt4ZsFGyXbwHkPqeLksPuOzVqYufkf2fwl2rudnItDD/B3YM2q5zs0xkbgOs54z4In6bx7st5qEUR12Vw8NF/JbkX7tFh9Q58cdM49q3OO9MUx+5dAhuM3cvaWQ/sOoEWspvrA0VvunB/x9zLbV+5F9+MBNh8BPH8fj90j5Gq7tFzP+XjddsKJY7x/vtpTYu/luWJq6cMVr2vkn5rKgxLR+wVRma6Z3LbG7f2qDzEsA5TKf71zxDRu11SMvUXjPuWchZ+LtpB55thl98uBiez5nqW+jObXjmcyeB6MrVM7Nu+X7lLfAY3xaI4ctvuQHW8Xngcnsn1wP8+rdLb/3XEtzIjdk+TLC8KVTo7amMTlfhiLVT6Ij1USZI8bj2ujlHmXYnu0M+/WeWQPl4Pvws47Y3nfP0+e5Vs/8ZrsK3rK7I0fIQYfAvcHPgDaq2i3AZ7Lcwd4HnzPMdfmqGus7rshcxeA+C1Ae/C/AH7WkBs8s1Z41zYS9GWs+eGXcZpHbWc+1aCrCXh7eeas4n4/DnJBxpz1jeTPEaAVgnYh+n8ahDXilYCEE/PJ6JsKeA38xLuBHwb0A8/StHnf3p4y9z1vSM88ydbRvQB1rVHsbF21IgYNvRDI19DLjgehCONeBR1X+dH1ZXmaermB/TwzeJfgPlu927jPeuaugf3smyybGUfa/XVt5s/aXJTJXqNL4KNyjLEP/bmghjB52zrY6m8qu2n/Ni/8jQmybdmI8RtjLIu7AVaj/2esvaHzSdB7al9MJqLzORX6tkmn9b/FrWVXV8ks87LXS1Mvd+7nWsusFefmuJe42T/8uv82gK952jvsktg9/l5nzx7s7AlDnfc/5lINZ67VD1ND/R/+NzAGceuSCON4itYJ649ForVFnO5B+2qnTqrOMyJh6mpLewG6+G3rM91Nk8Y7Qb7bt3PuJdLKj7cT2Xmf0Vp8x6lTj6YO/Cbg646zLpefnbOi8DjnU+pl83s5aqYTNZ/ex7BOT8L87H11Fb4zATcGzFTMWTfznfYkZ484F7Qxku/ih99+rMyWpLkPfEH5NwH8fZz9ZxagDZ7Lj1Arf5tyhHD7Yfb9XHlC+A5iUTOdPf6JWCPXx+r2qd9gTm1KmfurI/HNwHzf9szdB78Z7oSN9wAqwD/dE+aen9/gTuZ3wKSpGerpzHkJPAXaP5qg/U/oOQ+8lyp3eE9bjjFuQt/BwNypbAJtH+9U+G2NvNDVLmG+fT3ohfdwvOsZFXuP4DvYNN6hg34R75wgd3Lsfekgnm9F/3P2TFTO9pfveWXUnt+CAG+i/wro4/fdWWgvcu4O+E1uBp5fhwC/XW1B+17QdqNd3VkHy6W3Lu/pWD/ZbzQ53tGONnbpWN7NzLE/2NwlfiIwd2UF4JuIdr+E+R6wTHG4zTM+m47njoA9kNsL2kbAeJ1Hm3wTw/Xo+wJzqGzv6YBfBE9n+XOPU288zDhovhXkkz7cg9RujvYgyO6UHW2S5pvO3fLzDt3jJtS/TLq5X/FM5B3ZvwLzrYz8kzT36rxjA0939J2BNu8ZashHz6SN/dSzD/1jJZuBrt3AlTLm+9FyJz4TJLsdvJcAfq17yK7HUT/Z+G11aPYOI1cM92FcfmO/GGOeIj8s8M0dJ+uAMz0TT/JXA8+LoG3NGJ908s1d10q0FwMv452pxuD6+pPWF9/9yxLh+pqaY30t1fpqorzw/Nzra5ZyoKqNu61T+B4KuBCwKmm+TR3PvuaugyqxeJwTRH3ItXm+szY3yiauxZHO2rwOPIvRvi0Zndvrjm7eWb0MuV+mzfeCxRi7Xtqsm06AHfLP5eAb7ZtajnnHbzpp6F8KGAKeEsWSsT1NPmucMfcAbI+Sf0rRzqjNtVYZsl00Rs9j2Dvy+fU36fx89J315fcS5j9EvF9+BH3TxMO9eQR0NKcfAc3QHqZ48J5imOpPylV06tjLwMf7K9ab05W/k5w118s3a441bKF8dW3M1uvBczZoFzi58I7uSY7HL25uvSbb2jhjFzr9hJ/74RqsLczzhXd39EuzE/CeGbdznnOv5+WJLe+4avNdAe1K2ktHx+6r7LeEssB8X3Trfv4/Z4fWDWO/F/0rAD8WbfVR7oNx23+fye6fIf9OiO2Ftp2rJvs6Y09zzqn9eez/UnTe2VwgHfXRbu3kL8+mBeJ7Cfhez+wfrF/s3RW/89PffGfn/zt4p8z/7PB/R1sD803JnonXgf4A2sUpc8bwf4dLpOcR9K1mXcq6HPRdntk/LwhM7Uhd3cA33Avnxv+Jnar4rdK8eMb+WTF+MrZ/D4aO4sC8R3TO4esVwiU6H7h38rsiv21PxTgD8fyS3hvst8IBwAuBfwe+CVxLwKy/TgXfnrSpuchXy6nVqql9bsrUi6x5ZoO/E9o8f/m+8V8Eu4M7","eJztWmuQVcURPudcrbUw+ACkBEERUFBBXi4iFUCCEAmvVaSiBCSKAoooYkBEXgLKYpAghESU1SQiQbAM6vqqRZBXwkPARdRoFjUoqQilJFgiFnvPzffd+SZnzrl3YRGSyo9sVW/3zPT09HT39DzO/bnvee0zmczZlZnMds/z/p4ywPIw0feA5znwrAvi7aWpqDwKfduAx7YR10kbPED9Fqh+UpjJbHH4VkF+nTDqa+vvDqKxOqSj9naewRXCBcBd3fbKuB5JuS78VGNUBPH61gk+wlleJNOV9Zljt4nQozyMxloZRnzlYVwf4q9Dw59Px92OPQ9pjPnQ80PVt4Ld+gS58/sl2mcEpn0cZH/jGb5Bqrfyrw/iuriw24+XbwNs8A3vhkTbmxmnDjIvtmPIDi1Q/siLj+Vi6jXIzhVylmucnWnTn3UPov9OyV0sPzQIcmVamrz55jUziPMRL0/Mx8Iw6FQBHUqlz0atE9t3bZgr37Zdhz4V6Yi3o5crf57k1oROl0uHpRijhua3IxOXP07lazLxOOkhOXu1Bjaq7XTIvRT4MOT1QJ9/oP0i8I4FPR64GfQ/WTakDWizdWkzzyWAPqj7WmOSJrQFD/9WC18hXc/1I1veD7nkuwPlg8CHIfMp2arSsXsRoG5o2j4F/QX4vk2b+uWAnqDnQz7L0yWjSHy2/9nioy6NoOut6chH7aBLB9ST/+WM4aH/Oe8StHGeHaR/hzz+Yf2fwbdD2Mq19dPQ5/UgwndB7lrQj6Odtmf8r2D+E2a/Sah/BjwsW9tbfAD6PAG6oWxFG9h+FrfGuCMkj/rXcvDLadPfxsZq+bKFgxeg78SMKTN/LmWcCm9C20uh4aOtnpSPawgzj2xF+/Uq21xi8S7gvWjvKFtfmVibpeI7X7gmxnwZ9J0qP57AXwHvABQpBns78vj3qOotngy9O2tt9NF6qpSuT4B+F3ULvMiPXBOHUcc5W7wR7QFolocyZzq4CG17vIif9bVBc87E8xVfnoMbKm5Yvg86XObgYWgb4xs+N7a+Rfn9PLmlKsjGB+beC/1KMCfm/WtQPg/0TNCfoJ70CIy5yTP7VTPZifvmHI07XnXMtT1FvwB6TWhknZk2ZcIhlBcCPwD4CHQDQA8zlex6Z3y1wXiz/Cg+eY54BPA2yqMA3Js4fmHa5PjveWY/JH208T+Q3boFcdudJ3tzzxmMdsYy96Z30b8tyk1DUyZ8IN6s/UEP4bpiTgvMWhyK8nvyzZPABZjDELQ9qVzRMzAxsMQze/uoTBSbjJHpKF+gPfB90KsApdBnM9p7Ybz6oVkT61E+H+XaGVMmzJKsFcpnxNeA/wPJGyTdr9T8G6G+GHL+mjH07WjfAnoPoLliaYDOJzZuHgPPSUeJs+ReaetvgNyRssM8+Yp2mQp9+kn3Q745+/3Qya1WF+Zu7jdF2udt/p2QZy+24w4Nc/Vw6XLQl1aaWLR+uFm6TaXtZEvWrQW9C9BI/RumjA+ZV1dI3k3SxZNurfz43E/1zdxZV925Fzn6WtrOnXZoFZp4XKa5vg66LqCB5mF14R/X8xqtgx+hbpni+hTxFEqXjcr390E+z46bvPxnpucUG7GxQGdQf7fmXsz8D1yGuoWKPa7fAtCF2n+W61zayxmHOfJme04Jo/XKM0lGfrlC43ZHvzqA3aAnos9s1H8O+EvalAnfl+yhVpYfxUcvmxOkc22VL0H7ocQZnLbaBLl9JO8M4P4Yi+cx0oWAMp6NUGfPXWP8aN8mjEL/V5wz2QDpxHpLj4Cc3wKfCdxIY1U4e/Vr1AvgQ/ajgP2+WcvT0EaI5arKeCzYubrnBPr7RvE+7fj4Aoz5HsbhOvsCPA9wXqB5pypBW3/Amyhf5UcxS30Yq2vC6Nxl4zZ7pgFuqbjtk4r72PbJnqcrTf661MrB2D+Q3e7hGVi+GQjcGbgT5DVRDBc4Z2/SXCv7meP9yIavBmYNbQ91DuKeov2PPD/W/rNUsTI7qH5ubyx7vOIbYL9hjs9PBs8LDv3vPckz/Kw7VfzNUb6R+6D0sveL/ih3AU8d+kFniFBtPxHvr4B5hr9I9XY/8NJmfZNmnrI0YbbGPSAZPdBnquY5THyTHZ2vBf8QtbeQT56VH6ZLRrnDnz2rovxqJn5HOg28Z0lP+mRbOt4nm++Vc95PvB1kz6+gN8tHScz2twAvJe6/hMvU3jdxNsied1BfojFfk27Mh2Ua37aVKJdZXThWO+m/HrDU0ZPwcWLfSu6Zrg5H228HOvc+5ttCZ89e6dBt5INi+WhwOi57H8q2jnx7Ent9Nt9JRmMnlpP7a1X7rdu2F/OfAztOg83moFyfZx+UL8zE7W/h0TCKkdCJi6aZXHvZ+LH0XPG39HJ9PzdPjC2qQud+kDkynWuTN9K5c/4koQ/PuHu9uD0s72/y+NxL8Bam4/KWJMrD/VxbW3qWM4cjjXGkGHPhb17+eLX858Inn1Thx+IwrsvRsIVy52zFci/QHx2lTz5bE8bLVmPkyy2IQb6hEK/2zX68n3kc7aNR/lwx1jQTt29DPz5uU/Qn8N3zYbStU7wNdmjiDZDL9oOA6bJHPfmzQDotw1i807UFvAWop7He5hsdeHjn5z59C+Acyegm+3TinSBhk1bSfRvadwDXAEyBnG6+WX8dIYPnlnvRPt7puz2M4mSgFz9TWFu45wr3vFGVL/L92b7J2HPbj1VuUp+k/OOVnbSFK/94bZJvnf4Cfq2b2KO6wId8H6KfLuf5CD5sCbwa0CRl7u4u/+AwyqVJW3eVvt2CI6+nOyD7Ged9y/K5dcu0/q8M43ZfnM4v938RsnOFvjUT++C4PPYhPVv7v90juJ/OSx/Z//+H/y40hy+edvLb6fLZFGcPL0IcFyN+Ld9o8Iz2o/XMe8lI1BWjrg3o3lxTyq9LAvM28DzGGap4GS7cHm1/0Dj228griqWxefbvEwmdqsFzIsd9znkTSMb/8YyzUPimPGf1EzWfuencuv156giLnTemSzDPUxN7o32fOhn9ewYR33573+X3BcAM8fGNxMbLg5I7E7Zsj/67A3PHbYy+vIuf5uXm4GOBkkS5VhVzPFG+C6s4EybjZKbDtwh1D4S54yf1+C56vRbGy5P+wzH1UDXsS+AZ9GPgroqt7nz3V37h97MpnrkPsI7Y/R7J+/ROz+D6PM/xHVx9mX8egszBTo7hG3MnvgGD93doDyCvDDyL+Lbo3JW36m1qON+CwH83MO+WZ6XMHXOudN3qxOQ7oLtABn24iO/den907TgEwMCYAVTDN3to0s6kOfYg2S+LwT8WuC7POY7fPpN81tv3C343/ed3jFk7/lxnf+hWDT9mv8lC552gN4A+Ezo0s29kKfMmvMjGOKCLZ94UJsrm7YT5vYR7RCpj7gDN+T2QPkK5QPeJpZJbC7g7xtyM9rWSzftIA9mkb8q8r2TPeujXUjZe4awD0gMS7+ZPgLcFxpsiP/N7ejOdN8lzmG+tjKGUeSPkHX6fbJTFAOa4AYk3m32Q8yzkdAPMkQ5twDtJfSt13mXeWO2Z3Hg8PjyWvEF/b8W4rambzq8jAWthv23Qg/sP9+wxaOP960Bg3nTYl3fHeox10MM981uEiwG9UTchNL9HKc3E1xfP6Xeg/7n8luSZt1/Gz2i0vwp8D/Th/bSfs75G0Teo+zX6fQOeTaBXykZbhG8IzfdByr0VfE9VkYOrm9fc+3t/P7ePu9ffCXoCz1jqs178NTXv56HLXscGxJOddVbm6Er9rxP9IuBT8fGbAd/3v3RyION8lcr8rZKfMm/UzGELgRcE5o13gnzKsxx/A0Pf2O+cfDe819HrFsmmX2vlmfex2vEMJ4es8PKf+WhL+vUNjDfNNzoOlF/5pnBAtmPO3AF5gew8HHRT3UH+5Kxl2oX5o0LfUsfJVwPT5g2RdD3NcyrzTeKttLtsT7s0QHuZY5/7IeP31VyD1VmjI6XPwSpiqybab8McylVnY3G5Z75X3AXdzwN0PY6ckU/nF527YOcq4oBvcx6/JaSj3NHa0YNl6tfWuRc/DHqE5nIh2k4S/zOY57UYk+VyjRceIf6OZS78rvyV4rDfEWLweMcqTdyfvw3z96mpsR4LjF7ZHJD4ZuNJBn97wO9P+yCLOZnfzWvZb46B+c5PmrmhCeB1tH8I/LxkfSkd+B3uEY6H+ha++f0I8c9Qz/e/xaA781yEoe/Dvz+ifDXamE96psx73+3S6QXAOynz9pe9C9rvk2H01tg3cZYlMPfzG+YUm3vynC/4LndI9lmlM9cu8bcAnOObfYLlAn3D6oDyQb09TgbvMM/81oJnvabMB45vT7G/G0CfZ2WjqzE3rvn5avsX5/nTgQ=="]
def cores(w,ret=0):
 A=list(range(15))+D+[w];nc=len(A);I={a:j for j,a in enumerate(A)};kx=I[xp];ky=I[yn];kw=I[w];h=[sum((ne[e]>>j&1)<<I[j]for j in A)for e in A]
 def add(a,b):
  h[a]|=1<<b;h[b]|=1<<a
 for a,b,k in oa+ob:
  if k:add(I[a],I[b])
 for a in hh:add(I[int(a)],kw)
 T=[np.array([int(d[a]+s*(P[a]+R[a]))//2-3*int(a==k)+(h[I[a]]>>I[k]&1)for a in A])for s,k in ((1,xp),(-1,yn))]
 Q2=[d[A]-tt for tt in T];Q1=[(d[A]+sg*(P[A]-R[A]))//2 for sg in(1,-1)]
 def mask(a):return sum((1<<j)for j,k in enumerate(a)if k)
 F=list(zip(ff,[1]*4));F=[(f[A],q)for f,q in F]+[(q,2)for q in Q2]+[(q,1)for q in Q1]
 M=[(mask(f>0),mask(f<0),q,f)for f,q in F];NW=[(mask(s==1),mask(s==-1))for s in T]
 def check(a):
  n=h[a]
  for b in range(nc):
   if a!=b and (h[b]&n).bit_count()>2-(n>>b&1):return 0
  for im,(ps,ns,q,f)in enumerate(M):
   p=(n&ps).bit_count();nn=(n&ns).bit_count();fa=int(f[a])
   if im<4:
    if (fa<0 and (p>2 or nn)) or (fa>0 and p>(1 if A[a]in(0,1,2)else 0)) or (fa==0 and p>2):return 0
   elif nn>p+4*fa+2*q or (fa>0 and p>1):return 0
  for ps,ns in NW:
   for sg in(ps,ns):
    if sg>>a&1:
     if (n&sg).bit_count()>2:return 0
     for b in range(nc):
      if (sg&n)>>b&1 and (h[b]&sg&~(1<<a)) and (n&sg&~(1<<b)):return 0
  return 1
 # Caution on partial edge pruning: p in nn<=p+... is not yet fixed until all free edges are specified. At leaves only.
 p0=[I[j]for j in D if abs(P[j])==2 and not R[j]];r0=[I[j]for j in D if abs(R[j])==2 and not P[j]]
 ixp=[(a,b)for a,b in it.product(p0,r0)if all(k==a or k==b or (h[a]&h[k]).bit_count()+(h[k]>>b&1)<=2-(h[a]>>k&1) and (h[b]&h[k]).bit_count()+(h[k]>>a&1)<=2-(h[b]>>k&1) for k in range(nc))and (h[a]&h[b]).bit_count()<=1]
 def walk(i,bits):
  if i==len(ixp):
   if all(check(a)for a in range(nc)):yield tuple(h)
   return
  a,b=ixp[i];yield from walk(i+1,bits)
  if (h[a]&h[b]).bit_count()>1:return
  if any(k!=a and k!=b and ((h[a]&h[k]).bit_count()+(h[k]>>b&1)>2-(h[a]>>k&1) or (h[b]&h[k]).bit_count()+(h[k]>>a&1)>2-(h[b]>>k&1))for k in range(nc)):return
  add(a,b);yield from walk(i+1,bits|(1<<i));h[a]^=1<<b;h[b]^=1<<a
 yield from walk(0,0)
def fans(w,x,y):
 axesx=set(C.S[x-15]);axesy=set(C.S[y-15])
 grade=tuple(1 if i in axesx or (i^1) in axesx else 2 for i in range(14))
 Dlab=set(D)
 rem=sorted({int(a)if b==x else int(b)for a,b,k in oa+ob if k and x in(a,b)}|{w})
 assert len(rem)==4 and y in rem
 grade=list(grade)
 for a in rem:
  for i in C.S[a-15]:grade[i]-=1
 if min(grade)<0:return
 sig=int(P[x])//2
 I=[i for i in range(15,99)if i not in Dlab and i!=w and (d[i]!=-1 or P[i]==-sig or R[i]==-sig)]
 # private far sites adjacent old root u or v: must have opposite sign of corresponding centered 121.
 L=[[]for k in range(14)]
 for i in I:
  a,b=C.S[i-15];L[a].append((b,i));L[b].append((a,i))
 def go(g,sel):
  if sum(g)==0:
   cand=tuple(sorted(sel+rem));assert len(cand)==12
   yield cand;return
  k=next(i for i in range(14)if g[i]);lst=[o for o in L[k]if g[o[0]]>0 and o[0]!=k and o[1]not in sel]
  v=g[k];g[k]=0
  for line in it.combinations(lst,v):
   for h,j in line:g[h]-=1
   if min(g)>=0:yield from go(g,sel+[j for h,j in line])
   for h,j in line:g[h]+=1
  g[k]=v
 yield from go(grade,[])
def fcore(neigh,seenroots):
 # Check known c-root incidences and all mandatory original cycle edges. Other c labels not in N(x) do not belong in this calculation.
 A=set(neigh)|set(k+1 for k in seenroots)
 le={a:{b for b in A if ne[a]>>b&1}for a in A}
 for a,b,k in oa+ob:
  if k and a in A and b in A:le[a].add(b);le[b].add(a)
 return all(len(v)<=1 for v in le.values())


def sites(a):
 while a:
  b=a&-a;yield b.bit_length()-1;a-=b
allbits=(1<<99)-1
def pm(a):return sum(1<<int(i)for i in np.flatnonzero(a))
def twograph(w,wx,wy,details=False):
 G=L[:];U=[allbits^(1<<i)for i in range(99)]
 for a,b,o in oa+ob:
  if not o:U[a]&=~(1<<b);U[b]&=~(1<<a)
 for i in D:
  if i not in (xp,yn):U[w]&=~(1<<i);U[i]&=~(1<<w)
 for p,nb in [(i,ne[i])for i in range(15)]+[(xp,wx),(yn,wy)]:
  if G[p]&~nb or nb&~U[p]:return 'fixed'
  for i in range(99):
   if nb>>i&1:G[i]|=1<<p
   else:U[i]&=~(1<<p)
  G[p]=U[p]=nb
 vx=(d+P+R)//2;vy=(d-P-R)//2;xx=np.array([(wx>>i)&1 for i in range(99)]);yy=np.array([(wy>>i)&1 for i in range(99)])
 W=vx+xx-3*(np.arange(99)==xp);V=vy+yy-3*(np.arange(99)==yn);ds=[(d+s*(P-R))//2 for s in (1,-1)]
 F=[(f,1,'121')for f in ff]+[(f,1,'129')for f in ds]+[(d-f,2,'236')for f in(W,V)]+[(f,0,'028')for f in(W,V,-W,-V)]
 ca0=next(i for i in range(3,15)if W[i]==-1);cb0=next(i for i in range(3,15)if V[i]==-1)
 dm0=lambda ii:3*(np.arange(99)==ii)-np.array([ne[ii]>>j&1 for j in range(99)],int)
 F.extend([(W+dm0(0)+dm0(ca0),2,'pivot'),(V+dm0(0)+dm0(cb0),2,'pivot')])
 if any(max(abs(f))>1 for f,q,tag in F):return 'unit'
 fixed=tuple(range(15))+(xp,yn);rows=[[]for i in range(99)]
 for f,q,tag in F:
  ps,ns=pm(f==1),pm(f==-1)
  for i in range(99):
   si=int(f[i]);dd=4*si+2*q
   if tag=='121' and si<0:rows[i].append((ps,2,2));rows[i].append((ns,0,0))
   elif tag=='121'and si==0:rows[i].append((ps,0,2));rows[i].append((ns,2,4))
   elif tag=='121':k=int(i<3);rows[i].append((ps,k,k));rows[i].append((ns,k+dd,k+dd))
   elif tag=='pivot'and si>0:rows[i].append((ps,0,2));rows[i].append((ns,dd,dd+2))
   elif tag in('129','236')and si>0:rows[i].append((ps,0,1));rows[i].append((ns,dd,dd+1))
   elif tag=='028'and si>0:rows[i].append((ps,0,2));rows[i].append((ns,4,6))
   rows[i].append((ps,ns,dd,'diff'))
 for f in (P,R):
  pp=pm(f==2);nn=pm(f==-2)
  for i in range(99):
   fi=f[i]
   if fi:
    opp,same=(nn,pp)if fi>0 else(pp,nn);rows[i].append((opp,int(abs(fi)),int(abs(fi))));rows[i].append((same,0,0))
   else:
    rows[i].append((pp,0,2));rows[i].append((nn,0,2))
    if i>=15 and not d[i]:rows[i].append((pp|nn,0,2))
 for i in range(99):
  rows[i].append((allbits,14,14))
  for j in fixed:
   if i!=j:
    co0=2-(G[j]>>i&1);rows[i].append((G[j],co0,co0))
 H0=[r[:]for r in rows]
 def apply(i,inc,out):
  if inc&~U[i] or out&G[i] or out&inc:return -1
  inc&=~G[i];out&=U[i]
  for z in sites(inc):G[z]|=1<<i
  for z in sites(out):U[z]&=~(1<<i)
  G[i]|=inc;U[i]&=~out
  return bool(inc|out)
 for sweep in range(50):
  changes=0
  for i in range(15,99):
   if G[i]&~U[i]:return 'tri'
   inc=out=0
   for row in H0[i]:
    if len(row)==3:
     mask,lo,hi=row;c=(G[i]&mask).bit_count();u=(U[i]&mask).bit_count()
     if c>hi or u<lo:return 'row'
     if c==hi:out|=mask&~G[i]
     if u==lo:inc|=mask&U[i]
    else:
     p,n,v,_=row;pk=(G[i]&p).bit_count();pu=(U[i]&p).bit_count();nk=(G[i]&n).bit_count();nu=(U[i]&n).bit_count()
     if nk-pu>v or nu-pk<v:return 'sign'
     if nk-pu==v:out|=n&~G[i];inc|=p&U[i]
     if nu-pk==v:out|=p&~G[i];inc|=n&U[i]
   dd=apply(i,inc,out)
   if dd<0:return 'clash'
   changes+=dd
  for i in range(15,99):
   for j in range(15,i):
    lo=(G[i]&G[j]).bit_count();hi=(U[i]&U[j]).bit_count()
    amin=G[i]>>j&1;amax=U[i]>>j&1
    if 2-amin<lo or 2-amax>hi:return 'codelta'
    if lo==2 and amax:dd=apply(i,0,1<<j);assert dd>=0;changes+=dd;amax=0
    if hi==1 and not amin:dd=apply(i,1<<j,0);assert dd>=0;changes+=dd;amin=1
    if lo==2-amin:
     oa0=G[j]&~G[i];ob0=G[i]&~G[j];d0=apply(i,0,oa0);d1=apply(j,0,ob0)
     if min(d0,d1)<0:return 'cap'
     changes+=d0+d1
    if hi==2-amax:
     si=U[i]&U[j];d0=apply(i,si,0);d1=apply(j,si,0)
     if min(d0,d1)<0:return 'missing'
     changes+=d0+d1
  if not changes:break
 nx=wx&~((1<<w)|(1<<yn));ny=wy&~((1<<w)|(1<<xp));assert nx.bit_count()==ny.bit_count()==12
 X=list(sites(nx));Y=list(sites(ny));core=sorted(set(range(15))|{xp,yn,w}|set(X+Y));I={a:i for i,a in enumerate(core)};u=len(core);assert u==38
 O=[i for i in range(99)if i not in I];oc=len(O);assert oc==61
 def mat(a):
  def go(av):
   if not av:yield ();return
   i=next(sites(av));poss=(G[i]&a)or(U[i]&a)
   for v in sites(poss&av):
    if G[v]&a and not G[v]>>i&1:continue
    for rem in go(av&~((1<<i)|(1<<v))):yield((i,v),)+rem
  return go(a)
 mX=list(mat(nx));mY=list(mat(ny))
 def linear():
  G0=np.array([[(G[i]>>j)&1 for j in core]for i in core],np.int16);Xmask=nx;Ymask=ny
  pairs=[(i,j)for i in X for j in Y if U[i]>>j&1 and(not G[i]&ny or G[i]>>j&1)and(not G[j]&nx or G[j]>>i&1)]
  def iposs(rows,mask):
   return [(i,j)for i,j in it.combinations(rows,2)if U[i]>>j&1 and(not G[i]&mask or G[i]>>j&1)and(not G[j]&mask or G[j]>>i&1)]
  m0=iposs(X,nx);m1=iposs(Y,ny);a0=len(pairs);a1=a0+len(m0);a2=a1+len(m1);main=pairs+m0+m1
  dd0={k:j for j,k in enumerate(main)}
  # Delete even the entries fixed by other sources from G0. Subsequent incidence equations force them again.
  local=X+Y
  for i in local:
   for j in local:G0[I[i],I[j]]=0
  aux=[];pathx=[];pathy=[]
  for k,(p,q)in enumerate(m0,a0):
   for i,j in((p,q),(q,p)):
    for l,(v,b)in enumerate(pairs):
     if v==j:aux.append((i,b));pathx.append((i,j,b,k,l,a2+len(aux)-1))
  endx=a2+len(aux)
  for k,(p,q)in enumerate(m1,a1):
   for i,j in((p,q),(q,p)):
    for l,(b,v)in enumerate(pairs):
     if v==i:aux.append((b,j));pathy.append((b,i,j,k,l,a2+len(aux)-1))
  allvars=main+aux;np0=len(allvars)
  xx=[I[i]for i in X];yy=[I[i]for i in Y];C0=np.zeros(u,dtype=np.int16);C0[xx+yy]=2
  residual=12*np.eye(u,dtype=np.int16)+2-(G0@G0+G0+np.diag(C0))
  if residual.min()<0:return 'core',None
  Aperm=np.zeros((np0,u,u),np.int8)
  for t,(a,b)in enumerate(allvars):
   i,j=I[a],I[b];Q=Aperm[t];Q[i,j]=Q[j,i]=1
   if t<a2:Q[i,:]+=G0[j,:];Q[j,:]+=G0[i,:];Q[:,i]+=G0[:,j];Q[:,j]+=G0[:,i]
  ub=np.all(Aperm<=residual[None,:,:],axis=(1,2)).astype(np.int8)
  fixedpf=[]
  def deck(a):
   spt=[w]+list(sites(a));possible=list(it.combinations(sorted(spt),2));used={tuple(sorted(i for i in spt if G[v]>>i&1)) for v in range(15)if v not in X+Y};assert len(used)==11 and all(len(p)==2 for p in used)
   for e in used:
    if e in dd0:ub[dd0[e]]=0
   avail=[p for p in possible if p not in used];assert len(avail)==67;return avail
  Xtic=deck(nx);Ytic=deck(ny);nd=len(Xtic)
  xa,ya=np.indices((nd,nd)).reshape(2,-1);S=np.zeros((nd*nd,u),np.int16)
  for i,a in enumerate(core):
   S[:,i]=np.array([a in k for k in Xtic],np.int16)[xa]|np.array([a in k for k in Ytic],np.int16)[ya]
  wX=np.array([w in k for k in Xtic])[xa];wY=np.array([w in k for k in Ytic])[ya];xok=(wX==wY)
  zrows=[];xr=[];yr=[];er=[]
  for ei,e in enumerate(O):
   e1=np.array([G[e]>>j&1 for j in core],np.int16);e2=np.array([U[e]>>j&1 for j in core],np.int16)
   temp=xok.copy()
   for j,a in enumerate(core):
    if a not in X+Y+[w]:continue
    if e1[j]:temp&=S[:,j]!=0
    if not e2[j]:temp&=S[:,j]==0
   ids=np.flatnonzero(temp);K=S[ids].copy();K[:,:15]=e1[:15]
   # old c-core comes first and its sixteen data are fully prescribed.
   if not temp.any():return 'empty'
   ok=(K@G0+K<=2).all(1)
   for j in range(u):
    zero=np.flatnonzero((residual[j]==0)&(np.arange(u)<j))
    if len(zero):ok&=(K[:,j]==0)|(K[:,zero].sum(1)==0)
   for f,q,tag in F:
    val=f[e];fc=f[core];pk=K[:,fc==1].sum(1);nk=K[:,fc==-1].sum(1)
    if tag=='121':
     if val<0:ok&=(nk==0)&(pk<=2)
     elif val>0:ok&=pk<=1
     else:ok&=pk<=2
    elif tag=='pivot'and val>0:ok&=pk<=2
    elif tag in('129','236')and val>0:ok&=pk<=1
    elif tag=='028' and val>0:ok&=pk<=2
   for f in(P,R):
    val=f[e];fp=(K[:,f[core]==2]).sum(1);fn=(K[:,f[core]==-2]).sum(1)
    if val:ok&=(fp+fn<=abs(val))&((fp if val>0 else fn)==0)
    else:
     ok&=(fp<=2)&(fn<=2)
     if not d[e]:ok&=fp+fn<=2
   if not ok.any():return 'empty'
   zrows.append(K[ok]);xr.extend(xa[ids[ok]]);yr.extend(ya[ids[ok]]);er.extend([ei]*int(ok.sum()))
  K=np.vstack(zrows).astype(np.int16);xr=np.array(xr);yr=np.array(yr);er=np.array(er);n=len(er);pfx=np.r_[0,np.cumsum([len(a)for a in zrows])];sta=pfx[:-1]
  from scipy.sparse import csr_matrix,coo_matrix,hstack,vstack,eye
  grp=coo_matrix((np.ones(3*n),(np.r_[er,oc+xr,oc+nd+yr],np.tile(np.arange(n),3))),shape=(oc+2*nd,n)).tocsr()
  gm=np.zeros((oc+2*nd,np0),np.int8)
  for off,tic in((oc,Xtic),(oc+nd,Ytic)):
   for j,key in enumerate(tic):
    if key in dd0:gm[off+j,dd0[key]]=1
  struct=[];bstr=[]
  def structrow(pos,neg,v):
   h=np.zeros(np0,np.int8);h[list(pos)]=1;h[list(neg)]=-1;struct.append(h);bstr.append(int(v))
  for x0 in X:
   structrow([j for j,(a,b)in enumerate(pairs)if a==x0],[],1)
   structrow([j for j,(a,b)in enumerate(m0,a0)if x0 in(a,b)],[],1)
  for y0 in Y:
   structrow([j for j,(a,b)in enumerate(pairs)if b==y0],[],1)
   structrow([j for j,(a,b)in enumerate(m1,a1)if y0 in(a,b)],[],1)
  for k,(p,q)in enumerate(m0,a0):
   for i,j in((p,q),(q,p)):structrow([z[5]for z in pathx if z[0]==i and z[1]==j],[k],0)
  for k,(p,q)in enumerate(m1,a1):
   for i,j in((p,q),(q,p)):structrow([z[5]for z in pathy if z[1]==i and z[2]==j],[k],0)
  for l in range(a0):
   structrow([z[5]for z in pathx if z[4]==l],[l],0);structrow([z[5]for z in pathy if z[4]==l],[l],0)
  rp=[];rl=[];bb=[]
  def add(row,pc,t):
   l=int(np.minimum.reduceat(row,sta).sum());h=int(np.maximum.reduceat(row,sta).sum())
   lp=int(np.minimum(0,pc*ub).sum());hp=int(np.maximum(0,pc*ub).sum())
   if t<l+lp or t>h+hp:raise ValueError('interval')
   if l!=h or lp!=hp:rl.append(row.astype(np.int8));rp.append(pc.astype(np.int8));bb.append(int(t))
  try:
   for i in range(u):
    for j in range(i+1):add(K[:,i]*K[:,j],Aperm[:,i,j],residual[i,j])
   for f,q,tag in [(P,0,'center'),(R,0,'center')]+F:
    fc=f[core];fe=f[np.array(O)[er]]
    vr=[(fc,fe,-4*fc-2*q)] if tag=='center' else []
    if tag=='center':vr.extend([(fc==s,fe==s,np.where(fc==0,-100,abs(fc)*(fc*s<0)))for s in(-2,2)])
    if tag=='121':vr.append((fc==1,fe==1,np.where(fc<0,2,np.where(fc>0,np.array([a<3 for a in core]).astype(int),-100))))
    if tag=='028':
     fixedpos=[a for a in core if f[a]==1 and (a in (1,2,xp,yn)or (a==0 or a in (ca0,cb0))and (f is not W and f is not V))]
     # Only use proven signs at uv or xy here. Opposite sign layers in F include -W,-V by construction.
     fixedpos=[a for a in core if f[a]==1 and a in(1,2,xp,yn)]
     vr.append((fc==1,fe==1,np.where(np.isin(core,fixedpos),1,-100)))
    if tag=='236':vr.append((fc==1,fe==1,np.where(np.isin(core,[1,2,xp,yn]),1,-100)))
    if tag=='pivot':vr.append((fc==1,fe==1,np.where(((fc==1)&np.isin(core,[0,ca0,cb0])),1,-100)))
    for z,v,tar in vr:
     z=z.astype(int)
     for j,a in enumerate(core):
      if tar[j]==-100:continue
      pi=np.r_[[z[I[bb]]if a==aa else z[I[aa]]if a==bb else 0 for aa,bb in main],np.zeros(len(aux),int)];add(K[:,j]*v,pi,tar[j]-G0[j]@z)
  except ValueError as ex:return str(ex),None
  Bcore=hstack([csr_matrix(np.array(rl)),csr_matrix(np.array(rp))]);BP=csr_matrix(np.array(struct))
  Aeq=vstack([hstack([grp,csr_matrix(gm)]),hstack([csr_matrix((len(struct),n)),BP]),Bcore]).tocsr()
  beq=np.r_[np.ones(oc+2*nd),bstr,bb];bound=np.c_[np.zeros(n+np0),np.r_[np.ones(n),ub]]

  # Join the exact 26-point dark core to the two-star permutation relaxation.
  S0=list(range(15))+D+[w];ss={j:i for i,j in enumerate(S0)};cs=len(S0);TT=[j for j in S0 if j in I];MI=[j for j in S0 if j not in I];assert len(MI)==4
  ccands=list(cores(w))
  def join26(ib,srows):
   GS=np.array([[(v>>i)&1 for i in range(cs)]for v in srows],np.int16);basebound=bound.copy();os0=[v for v in range(99)if v not in ss];oi={j:i for i,j in enumerate(O)}
   for j,va in enumerate(S0):
    t0=G[va];t1=U[va]
    if any(int(GS[j,k])<((t0>>vb)&1) or int(GS[j,k])>((t1>>vb)&1) for k,vb in enumerate(S0)):return 'known-26'
   for i,j in it.combinations(TT,2):
    lit=dd0.get((i,j),dd0.get((j,i)));sg=int(GS[ss[i],ss[j]])-int(G0[I[i],I[j]])
    if lit is None:
     if sg:return 'overlap-fixed'
    elif sg in(0,1):
     if sg>basebound[n+lit,1]:return 'overlap-bounds'
     basebound[n+lit]=[sg,sg]
    else:return 'overlap-fixed'
   index38=np.array([I[a]for a in TT]);index26=np.array([ss[a]for a in TT]);bts=(np.int64(1)<<np.arange(len(TT)));kod=K[:,index38]@bts
   for a in MI:
    r0=er==oi[a];needle=GS[ss[a],index26]@bts;basebound[:n,1][r0&(kod!=needle)]=0
    if not basebound[:n,1][r0].any():return 'mi'
   Xh=[];Z=[];dr=[];indi=[];rv=np.array([[v>>i&1 for i in range(cs-15)]for v in range(1<<(cs-15))],np.int8)
   rr26=12*np.eye(cs,dtype=int)+2-GS-GS@GS
   for j in os0:
    ctip=[(G[j]>>a)&1 for a in S0[:15]];HH=np.column_stack([np.tile(ctip,(len(rv),1)),rv]).astype(np.int8)
    li=np.array([(G[j]>>a)&1 for a in S0],np.int8);ui=np.array([(U[j]>>a)&1 for a in S0],np.int8)
    ok=(HH>=li).all(1)&(HH<=ui).all(1)&(HH@GS+HH<=2).all(1)
    for a in range(15,cs):
     zz=np.flatnonzero(rr26[a,:a]==0)
     if len(zz):ok&=(HH[:,a]==0)|(HH[:,zz].sum(1)==0)
    if j in I:
     for bit in (X,Y):
      inds=[ss[a]for a in bit if a in ss]
      if inds:ok&=HH[:,inds].sum(1)<=1
    else:
     obits=set(kod[(er==oi[j])&(basebound[:n,1]>0)])
     ok&=np.isin(HH[:,index26]@bts,list(obits))
    for f in (P,R):
     qp=(HH[:,f[S0]==2]).sum(1);qn=(HH[:,f[S0]==-2]).sum(1);v=f[j]
     if v:ok&=(qp+qn==abs(v))&((qp if v>0 else qn)==0)
     else:
      ok&=(qp<=2)&(qn<=2)
      if j>=15 and not d[j]:ok&=(qp+qn<=2)
    for f,q,tag in F:
     fc=f[S0];nn=HH[:,fc==-1].sum(1);pp=HH[:,fc==1].sum(1);nunknown=int((f==1).sum()-(fc==1).sum());v=int(f[j])
     ok&=nn<=pp+nunknown+4*v+2*q
     if tag=='121':
      if v<0:ok&=(pp==2)&(nn==0)
      elif v==0:ok&=pp<=2
      else:ok&=pp==int(j<3)
     elif tag in('236','129')and v>0:ok&=pp<=1
     elif tag in('028','pivot')and v>0:ok&=pp<=2
    H1=HH[ok].astype(np.int16)
    if not len(H1):return 'empty-S'
    Xh.append(H1);Z.extend([j]*len(H1))
   HS=np.vstack(Xh);Z=np.array(Z);nS=len(Z);kS=HS[:,index26]@bts
   gpr=np.array([os0.index(z)for z in Z]);grp26=coo_matrix((np.ones(nS),(gpr,np.arange(nS))),shape=(len(os0),nS)).tocsr()
   ir=[];ic=[];vv=[];br=[]
   def addrow(big,sm,tar,pi0=None):
    i=len(br);a1,d1=big;aa,d2=sm;ir.extend([i]*(len(a1)+len(aa)));ic.extend(a1);ic.extend(np.asarray(aa)+n+np0);vv.extend(d1);vv.extend(d2)
    if pi0 is not None:
     jj,sg=pi0;ir.append(i);ic.append(n+jj);vv.append(sg)
    br.append(int(tar))
   no=([],[])
   for j in range(cs):
    for k0 in range(j+1):
     cols=np.flatnonzero((HS[:,j]*HS[:,k0])!=0);addrow(no,(cols,np.ones(len(cols),int)),rr26[j,k0])
   for f,q,tag in [(P,0,'center'),(R,0,'center')]+F:
    fc=f[S0];fe=f[Z];vr=[(fc,fe,-4*fc-2*q)]if tag=='center'else []
    if tag=='center':vr.extend([(fc==e,fe==e,np.where(fc==0,-100,abs(fc)*(fc*e<0)))for e in(-2,2)])
    if tag=='121':vr.append((fc==1,fe==1,np.where(fc<0,2,np.where(fc>0,(np.array(S0)<3).astype(int),-100))))
    for z,v,tar in vr:
     z=z.astype(int)
     for j in range(cs):
      if tar[j]==-100:continue
      co0=HS[:,j]*v;cs0=np.flatnonzero(co0!=0);addrow(no,(cs0,co0[cs0]),tar[j]-GS[j]@z)
   for zz in os0:
    a0=Z==zz
    if zz not in I:
     a1=er==oi[zz];ol=sorted(set(kS[a0])|set(kod[a1]))
     for k0 in ol:
      la=np.flatnonzero(a1&(kod==k0));lb=np.flatnonzero(a0&(kS==k0));addrow((la,np.ones(len(la),int)),(lb,-np.ones(len(lb),int)),0)
    else:
     for j in TT:
      lb=np.flatnonzero(a0&(HS[:,ss[j]]!=0));lit=dd0.get((zz,j),dd0.get((j,zz)))
      addrow(no,(lb,np.ones(len(lb),int)),G0[I[zz],I[j]],(lit,-1)if lit is not None else None)
     for m in MI:
      la=np.flatnonzero((er==oi[m])&(K[:,I[zz]]!=0));lb=np.flatnonzero(a0&(HS[:,ss[m]]!=0));addrow((la,np.ones(len(la),int)),(lb,-np.ones(len(lb),int)),0)
   bot=coo_matrix((vv,(ir,ic)),shape=(len(br),n+np0+nS)).tocsr();AA=vstack([hstack([Aeq,csr_matrix((Aeq.shape[0],nS))]),hstack([csr_matrix((len(os0),n+np0)),grp26]),bot]).tocsr();b0=np.r_[beq,np.ones(len(os0)),br];bd=np.vstack([basebound,np.c_[np.zeros(nS),np.ones(nS)]])
   print('JOINIM',ib,len(ccands),AA.shape,flush=True)
   rr=zlib.decompress(base64.b64decode(RAYS[ib]));assert len(rr)==4*len(b0)
   la=np.frombuffer(rr,dtype='<i4').astype(np.int64);AA.sum_duplicates();A=AA.astype(np.int64);b=b0.astype(np.int64);bds=bd.astype(np.int64)
   assert np.array_equal(AA.data,A.data) and np.array_equal(b0,b) and np.array_equal(bd,bds)
   assert A.nnz<100000000 and np.max(abs(A.data))<128 and np.max(abs(la))<=1000
   assert np.min(bds)>=0 and np.max(bds)<=1
   v=A.T@la
   lo=sum(int(a)*int(q)for a,q in zip(la,b));hi=sum(max(int(a)*int(l),int(a)*int(h))for a,(l,h)in zip(v,bds))
   assert (lo,hi)==[(57317,50593),(60846,54029),(63390,58182),(68145,58294)][ib] and lo>hi
   print('EXACT',ib,lo,hi,flush=True);return 'EXACT'
  states=co.Counter()
  for j,bb0 in enumerate(ccands):
   ret=join26(j,bb0);states[ret]+=1
   if ret in('HOLD','UNKNOWN','RAYHOLD'):break
  print('JOINRES',dict(states),flush=True)
  return tuple(sorted(states.items()))
 return linear()

rep={"0,1591":[[15,87]]};low=0;high=1;num=-1;complete=eliminated=0;LIM=1;PROBE=False;METHOD='highs-ipm'
for key,L in rep.items():
 t,ii=map(int,key.split(','))
 ph=L[0][0]
 P=C.to(C.first(t)[0]);R=C.to(next(y for j,(y,m)in enumerate(C.fields(1))if j==ii));R*=int(np.sign(P@R));assert int(P@R)==8
 hh=np.flatnonzero((abs(P)==2)&(abs(R)==2));xp=int(next(a for a in hh if P[a]==2));yn=int(next(a for a in hh if P[a]==-2));D=sorted(np.flatnonzero((abs(P)==2)|(abs(R)==2)).tolist())
 d=C.du[0]+C.du[1];ff=[(C.dc+C.du[0]+k*P)//2 for k in (1,-1)]+[(C.dc+C.du[1]+k*R)//2 for k in(1,-1)]
 ne,fx,op,orr=C.forcedDark(P,R)
 phases=[(o,z)for o,z in it.product(op,orr) if all(k for a,b,k in o+z if {a,b}=={xp,yn})];assert len(phases)==16
 oa,ob=phases[ph]
 parents={j for i in hh for j in C.S[i-15]}
 ws=[i for i,(a,b) in enumerate(C.S,15) if a>=2 and b>=2 and a not in parents and b not in parents and i not in D]
 for ph,w in L:
  num+=1
  if num<low or num>=high:continue
  oa,ob=phases[ph]
  L=ne[:];dark0=set(D)
  for b,c,sg in oa+ob:
   if sg:L[b]|=1<<c;L[c]|=1<<b
  for b in hh:
   b=int(b);L[b]|=1<<w;L[w]|=1<<b
  area=list(range(15))+D+[w];basecheck={}
  for x,y in ((xp,yn),(yn,xp)):
   ulabels=C.S[x-15];np0=sum(1<<(b+1)for b in ulabels)
   alls=0;valid=set()
   for fan in fans(w,x,y):
    nb=np0|sum(1<<b for b in fan);alls+=1
    # Each fixed neighbors' pairs have enough remaining codegree with x. No claim all feasible fans extend.
    if any((mask&nb).bit_count()>2-(nb>>b&1)for b,mask in enumerate(L)if b!=x):continue
    if any((L[b]&nb).bit_count()>1 for b in fan) or any((L[b+1]&nb).bit_count()>1 for b in ulabels):continue
    valid.add(nb)
   basecheck[x]=valid

  assert (len(basecheck[xp]),len(basecheck[yn]))==(23,23)
  assert sum((aa&bb).bit_count()==1 for aa in basecheck[xp]for bb in basecheck[yn])==481
  cnt=co.Counter();npairs=0
  for wx in sorted(basecheck[xp]):
   for wy in sorted(basecheck[yn]):
    if (wx&wy).bit_count()!=1:continue
    npairs+=1;print('FANKEY',hex(wx),hex(wy),flush=True);assert (wx,wy)==(0xb04840040000c402800050,0x8c90010005002205000028);res=twograph(w,wx,wy);assert res==(('EXACT',4),);cnt[res]+=1
    if True:break
   if cnt:break
  assert npairs==1 and cnt=={(('EXACT',4),):1};print('PASS: original #57 first fan pair (1 of 481), 4/4 core boards excluded.')
