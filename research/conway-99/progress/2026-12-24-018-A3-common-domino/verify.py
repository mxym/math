from itertools import combinations_with_replacement
from itertools import combinations,product,permutations
from functools import lru_cache
from collections import Counter
I=range(4);E=list(combinations(I,2));SIG=range(1,15);subs=lambda t,i:bool(t>>i&1)
def mask(z):return sum(1<<i for i in z)
def perm(t,p):return mask([p[i]for i in I if subs(t,i)])
relabel=[[perm(t,p)^b for t in SIG] for p in permutations(I) for b in (0,15)]
def aux(c):
 out={}
 for y in product(range(10-c),repeat=3):
  B={};a=9-c
  for k,val in enumerate(y,1):B[1+(1<<k)]=val;B[15^ (1+(1<<k))]=a-val
  vals=[B[mask([0,j])] for j in range(1,4)]
  for n0 in range(c+1):
   d=2*n0+sum(vals);N=B.copy()
   for i in I:
    w=d-sum(B[mask([i,j])]for j in I if i!=j)
    if w%2 or not(0<=w//2<=c):break
    N[1<<i]=w//2;N[15^(1<<i)]=c-w//2
   else:
    if any(N[1<<i]+N[mask([i,j])] not in (4,5) for i in I for j in I if i!=j):continue
    q=min(tuple(N[t]for t in z) for z in relabel)
    out[q]=1
 return sorted(out)

import sys,time
from functools import lru_cache
from collections import defaultdict
@lru_cache(None)
def permsN(N):
 n=[0,*N]
 return [ [0,*z] for z in relabel if tuple(n[t] for t in z)==N ]
def analyze(c,N):
 tic=time.monotonic();n=[72-c,*N];used=[x for x in range(15)if n[x]];sig=used[1:]
 # Orbits under simultaneous endpoint permutations and global sign
 G=[list(range(15))]
 ku=sorted(set(min(p[x]for p in G)for x in used))
 pairs=[(i,j)for i in I for j in I if i!=j];isd=lambda Y,i,j:int(subs(Y,i) and not subs(Y,j))
 Yp={Y:[t for t,(i,j) in enumerate(pairs) if isd(Y,i,j)] for Y in range(15)}
 idp={(i,j):k for k,(i,j) in enumerate(pairs)}
 DX=list(combinations(I,2))
 opts=[];forms=[];rowidx={};names=[]
 def rc(nm):
  if nm not in rowidx:rowidx[nm]=len(rowidx);names.append(nm)
  return rowidx[nm]
 # Generate group-averaged equalities on a canonical vertex signature type and every aggregated physical adjacency/second moment row.
 for i in used:rc(('n',min(p[i] for p in G)))
 for i,j in combinations(used,2):
  q=min((p[i],p[j])for p in G);r=min((p[j],p[i])for p in G)
  if q!=r:rc(('e',min(q,r)))
 for i in sig:
  for j in sig:
   if i>j:continue
   rc(('w',min(tuple(sorted((p[i],p[j])))for p in G)))
 # All six height constraints, safely aggregate to <=6.
 ni=len(rowidx);rc(('h',))
 def var(X,V,L,H):
  ss=defaultdict(int);ss[('n',min(p[X]for p in G))]+=1
  for jj in used:
   if X==jj or not V[jj]:continue
   q=ordr[X,jj];r=ordr[jj,X]
   if q!=r:ss[('e',min(q,r))]+=(1 if q<r else -1)*V[jj]
  for (i,j),key in second.items():
   ss[key]+=2*V[i]*(V[j]-(i==j))+(int(X==i)*V[j]+int(X==j)*V[i])
  ss[('h',)]=sum(L[idp[i,j]]==3 and subs(X,i)==subs(X,j)for i,j in DX)
  opts.append([ss[k]for k in names]);forms.append((X,tuple(V)))
 ordr={(i,j):min((p[i],p[j])for p in G)for i in used for j in used}
 second={(i,j):('w',min(tuple(sorted((p[i],p[j])))for p in G))for i in sig for j in sig if i<=j}
 rhs=defaultdict(int)
 for i in used:rhs[('n',min(p[i]for p in G))]+=n[i]
 for (i,j),key in second.items():rhs[key]+=4*n[i]*(n[j]-int(i==j))
 rhs[('h',)]=6
 for X in ku:
  UB=[0 if isd(X,i,j) else 4 if isd(X,j,i) else 3 for i,j in pairs]
  L=[0]*12;V=[0]*15
  inds=sorted([t for t in sig if all(UB[k]>0 for k in Yp[t])],key=lambda t:(-len(Yp[t]),n[t]))
  panels=[]
  for trio in combinations(I,3):
   bitX=[subs(X,i)for i in trio]
   if len(set(bitX))<2:continue
   aa=[i for i in trio if bitX.count(subs(X,i))==1][0];J=[i for i in trio if i!=aa]
   maskY=[Y for Y in sig if subs(Y,aa)!=subs(X,aa) and subs(Y,J[0])==subs(Y,J[1])==subs(X,aa)]
   panels.append(maskY)
  def rec(h,total):
   if h==len(inds):
    if any(L[idp[i,j]]-L[idp[j,i]]!=-4*(int(subs(X,i))-int(subs(X,j))) for i,j in DX):return
    if any(not 2<=sum(V[t]for t in m)<=3 for m in panels):return
    V[0]=14-total;var(X,V,L,None);return
   Y=inds[h];m=min(n[Y]-int(X==Y),14-total,*[UB[k]-L[k]for k in Yp[Y]]); 
   for z in range(m+1):
    V[Y]=z
    rec(h+1,total+z)
    for k in Yp[Y]:L[k]+=1
   for k in Yp[Y]:L[k]-=m+1
   V[Y]=0
  rec(0,0)
 return names,opts,[rhs[k]for k in names],forms
def refined(c,N,k,e0,raw):
 names,A,b,forms=analyze(c,N);del A; n=[72-c,*N]
 P,Q=1<<k,15^(1<<k)
 if min(n[P],n[Q])<3:return
 if n[P]>n[Q]:P,Q=Q,P
 assert n[P]==3;np0,nq=n[P],n[Q]
 # signed common domino: X0~Y0,Y1,Y2, X1~Y0,Y1, X2~Y0,Y2
 core=[P]*np0+[Q]*nq;cs=len(core)
 adj=[set()for i in core]
 def edge(i,j):adj[i].add(j);adj[j].add(i)
 for i,j in [(0,3),(0,4),(0,5),(1,3),(1,4),(2,3),(2,5)]:edge(i,j)
 if cs==7:
  if e0>=1:edge(1,6)
  if e0>=2:edge(2,6)
 hpair={(i,j):2-(j in adj[i])-len(adj[i]&adj[j])for i,j in combinations(range(cs),2)}
 if min(hpair.values())<0:return
 masks=defaultdict(list)
 for m in range(1<<cs):
  ids=tuple(i for i in range(cs)if m>>i&1)
  if all(hpair[x,y]>=1 for x,y in combinations(ids,2)):
   masks[(sum(core[i]==P for i in ids),sum(core[i]==Q for i in ids))].append(ids)
 other=[i for i in range(15)if n[i] and i not in (P,Q)];labels=core+other
 pop=[1]*cs+[n[X]for X in other];nlab=len(labels);ed=[(i,j)for i,j in combinations(range(nlab),2)]
 sec=[(i,j)for i,j in combinations_with_replacement(range(nlab),2) if labels[i] and labels[j]]
 rkeys=[('n',i) for i in range(nlab)]+[('e',i,j)for i,j in ed]+[('w',i,j)for i,j in sec]+[('h',)]
 rhs=pop+[0]*len(ed)+[4*pop[i]*(pop[j]-(i==j))for i,j in sec]+[6];row={nm:i for i,nm in enumerate(rkeys)}
 # For each physical core vertex: A3 pairs whose two supporting root classes overlap this vertex must use a rooted-9 panel of degree 2..3.
 HH=I
 pairs=list(combinations(I,2))
 price=dict(raw); ncol=0;total=sum(price.get(i,0)*v for i,v in enumerate(rhs)); assert total<0 and price.get(len(rhs)-1,0)>=0
 def col(X,v,C,Z):
  nonlocal ncol
  ws=[int(i in Z)for i in range(cs)]+[v[x]for x in other];count={('n',C):1}
  for i,h in enumerate(ws):
   if not h or i==C:continue
   count[('e',min(C,i),max(C,i))]=h if C<i else -h
  for i,j in sec:
   a=2*ws[i]*(ws[j]-(i==j))+(C==i)*ws[j]+(C==j)*ws[i]
   if a:count[('w',i,j)]=a
  ht=sum(subs(X,i)==subs(X,j) and sum(v[Y]for Y in range(1,15)if subs(Y,i)and not subs(Y,j))==3 for i,j in pairs)
  if ht:count[('h',)]=ht
  assert sum(price.get(row[nm],0)*h for nm,h in count.items())>=0
  ncol+=1
 for X,V in forms:
  if X in (P,Q):
   for x in range(cs):
    if core[x]!=X:continue
    Z=adj[x]
    if (V[P],V[Q])==(sum(core[i]==P for i in Z),sum(core[i]==Q for i in Z)):col(X,V,x,Z)
  else:
   for Z in masks[V[P],V[Q]]:col(X,V,cs+other.index(X),Z)
 print(c,k,e0,ncol,total)
def cases():
 for c,idx in [(6,0),(7,0),(7,1)]:
  N=aux(c)[idx];n=[72-c,*N];G=permsN(N)
  ori=sorted({min(min(p[t],15^p[t]) for p in G) for t in [1,2,4,8]if min(n[t],n[15^t])>=3})
  for z in ori:
   t=z if z in (1,2,4,8)else 15^z;k=t.bit_length()-1
   for e0 in range(1 if c==6 else 3):yield c,idx,k,e0
prices={
(6,0,1,0):[(0, 8), (1, 8), (2, 8), (3, 8), (4, 8), (5, 8), (6, 15), (7, 2625), (8, -119), (9, 8), (10, -387), (11, 8), (12, -75), (13, 8), (14, -389), (15, 8), (16, -77), (17, 8), (18, -1707), (24, -18), (27, 2), (31, 2), (41, -22), (42, -9), (57, -22), (58, -9), (72, -116), (82, 72), (86, 47), (88, -58), (98, -10), (99, 47), (101, -58), (111, -10), (112, 11), (115, -22), (116, 22), (119, -22), (120, 22), (122, 1), (125, 36), (127, -369), (129, 36), (131, -362), (134, -878), (158, 14), (164, -16), (187, 18), (191, 241), (192, 241), (193, -71), (194, 11), (195, 11), (196, -2), (197, -127), (198, 1), (200, 6), (201, 12), (202, 1), (204, 2), (205, 8), (206, -3), (207, 1), (209, 15), (210, -72), (211, 9), (212, 9), (213, -1), (214, -128), (217, 7), (218, 13), (221, 2), (222, 9), (223, -5), (226, -72), (227, 9), (228, 9), (229, -1), (230, -128), (233, 7), (234, 13), (237, 2), (238, 9), (239, -5), (242, 55), (243, 55), (244, 22), (245, 88), (246, 29), (247, 47), (248, -39), (249, -24), (250, 14), (251, 32), (252, -49), (253, -34), (254, 45), (255, -18), (257, -29), (258, -3), (259, 145), (260, -4), (261, -11), (262, 9), (263, -1), (264, -9), (265, -16), (266, 9), (267, -1), (268, -12), (269, 7), (271, -3), (272, 145), (273, -4), (274, -11), (275, 9), (276, -1), (277, -9), (278, -16), (279, 9), (280, -1), (281, -12), (282, 7), (283, 11), (284, 140), (285, -9), (287, -7), (288, -2), (289, -9), (291, -7), (292, -2), (293, -14), (294, -9), (295, -3), (296, -1), (297, 130), (298, -130), (300, -1), (301, 130), (302, -135), (303, -4), (304, -1), (305, -132), (306, 4), (307, -2), (308, 10), (309, 1), (310, -1), (311, -3), (312, -4), (313, -3), (314, 6), (315, 6), (316, -7), (317, 6), (318, -11), (319, -3), (320, -6), (322, -7), (324, 7), (326, 13), (327, -4), (329, -10), (330, 1), (331, 2), (333, 1), (334, -3), (335, -7), (336, 1), (337, -1), (338, -3), (339, 8), (340, 4), (341, -2), (342, 14), (343, 5), (344, 4), (345, 6), (346, -7), (347, 10), (348, -7), (349, -2), (350, 7), (352, 13), (353, 4), (355, 1), (357, 8), (359, 6)],
(7,0,0,0):[(119, -2), (216, -1), (234, -1)],
(7,0,0,1):[(0, 11), (1, 11), (2, 11), (3, 11), (4, 11), (5, 11), (6, 11), (7, 25), (8, 5804), (9, -4386), (10, 6332), (11, -4506), (12, -4359), (13, -4436), (14, 5539), (15, -5038), (16, -4892), (17, -4969), (18, -5012), (19, -5088), (26, -981), (31, -490), (35, -490), (37, -490), (44, -661), (45, -160), (49, -971), (53, -971), (55, -811), (77, 2), (79, -3), (81, -2), (85, -3), (87, -1), (119, 54), (125, 34), (129, 34), (131, 34), (134, 324), (136, -23), (138, 194), (140, -23), (142, -23), (146, -799), (150, -1063), (153, -4301), (154, -1957), (155, 975), (159, 821), (169, -486), (170, -3342), (171, -1149), (176, 685), (183, 3666), (186, 5), (188, 6), (189, 1473), (191, -6), (193, -6), (206, 6), (207, -5), (211, 530), (212, 44), (213, -489), (214, -490), (215, -490), (216, -471), (217, -22), (218, 1), (220, 22), (221, 98), (222, 6), (224, 22), (225, 79), (226, 7), (227, 147), (228, 28), (230, -139), (231, -329), (232, -330), (233, -330), (234, -311), (235, 47), (236, -91), (237, 46), (238, -92), (239, 212), (240, -39), (241, 46), (242, -92), (243, 194), (244, -39), (245, 239), (246, -41), (248, 1), (251, 20), (252, -22), (253, 1), (255, 22), (256, 588), (257, 6), (259, 22), (260, 570), (261, 7), (262, 638), (263, 28), (265, 2492), (266, 1954), (267, 448), (272, -120), (273, -6), (276, -102), (277, -6), (278, -148), (279, -6), (281, 469), (282, 449), (284, -1), (286, -1), (287, -120), (288, -6), (290, -1), (291, -101), (292, -7), (293, -147), (294, -6), (296, 449), (298, -1), (300, -1), (301, -120), (302, -6), (304, -1), (305, -101), (306, -7), (307, -147), (308, -6), (310, -2), (311, 17), (312, -2), (313, 17), (314, -130), (315, 3), (316, -2), (317, 17), (318, -112), (319, 2), (320, -158), (321, 3), (322, 11), (323, 21), (324, -65), (326, 8), (327, 10), (328, -10), (329, -1), (330, 7), (331, 10), (332, -612), (333, -7), (335, -96), (336, 42), (337, 586), (338, 7), (340, 82), (341, 607), (342, 47), (343, 4), (345, 167), (346, 172), (347, 110), (348, 113), (349, -170), (350, -103), (351, -728), (352, -169), (353, 56), (354, 59), (356, 623), (357, 44), (358, -94), (359, 45), (360, 4), (362, 607), (365, 625), (366, -681), (367, 4), (368, -680), (370, -727), (372, 27), (373, -104), (376, 4), (378, 4), (379, 80), (380, 63), (381, 58), (382, 60), (384, 2), (386, 560), (388, 607), (391, 562), (392, -708), (394, 5), (396, 4), (398, 598)],
(7,0,0,2):[(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (8, 1), (9, 1), (10, 1), (11, 1), (12, 1), (13, 1), (14, 1), (15, 1), (16, 1), (17, 1), (18, 1), (19, 1), (136, 21), (183, 160), (221, 15), (239, 15), (256, 15), (272, -26), (287, -26), (301, -26), (314, -26), (337, 26), (356, 26), (365, 26), (366, -26), (368, -26), (370, -26)],
(7,1,0,0):[(112, -2), (196, -1), (229, -1)],
(7,1,0,1):[(0, 6), (1, 6), (2, 6), (3, 6), (4, 6), (5, 6), (6, 6), (7, 190), (8, 6), (9, -4833), (10, -3879), (11, 6), (12, -4830), (13, 6), (14, -3989), (15, 6), (16, -4826), (17, 6), (18, 6), (25, -74), (28, 8), (32, 8), (42, -69), (43, 13), (47, -1409), (51, -1353), (58, -69), (59, 13), (87, 123), (93, -61), (97, -1), (100, 123), (106, -61), (110, -1), (112, 216), (114, -31), (123, -108), (125, 81), (126, -196), (127, 42), (130, -196), (131, 65), (134, 10), (136, -85), (140, -141), (144, -816), (153, 731), (158, 150), (159, -55), (160, 619), (164, -240), (173, 1133), (174, 137), (175, -619), (177, -1133), (188, 168), (193, -129), (194, -68), (195, -68), (196, -22), (197, -89), (198, 4), (199, -2), (201, -1), (202, 30), (203, -2), (205, -1), (206, 18), (209, 222), (210, -127), (211, -65), (212, -65), (213, -19), (214, -90), (217, -1), (219, 28), (221, -1), (223, 16), (224, 1), (226, -127), (227, -65), (228, -65), (229, -19), (230, -90), (233, -1), (235, 28), (237, -1), (239, 16), (240, 1), (242, -72), (243, -30), (244, 16), (245, 42), (246, -44), (247, 76), (248, 80), (249, -63), (250, 4), (251, 60), (252, 64), (253, -80), (255, 139), (258, -46), (259, 25), (261, 58), (262, 124), (263, -99), (264, 31), (265, 34), (266, 100), (267, -124), (268, 18), (269, 156), (271, -46), (272, 25), (274, 58), (275, 124), (276, -99), (277, 31), (278, 34), (279, 100), (280, -124), (281, 18), (282, 156), (284, -4), (285, 18), (286, 45), (287, 157), (288, -140), (289, 35), (290, 29), (291, 141), (292, -157), (293, 31), (294, 185), (295, 4), (297, 78), (298, -55), (300, -55), (301, 78), (302, -51), (304, -60), (305, -97), (306, -17), (307, 34), (308, -140), (309, 92), (310, -49), (311, 26), (312, -144), (313, 85), (314, -74), (315, -232), (317, 123), (319, 126), (320, 3), (321, -54), (322, -29), (323, 6), (324, 103), (326, 511), (327, 102), (328, -38), (329, -67), (330, -21), (331, -193), (332, 55), (334, 88), (335, -29), (336, -33), (337, 596), (338, -68), (340, 40), (341, 6), (342, -193), (343, -64), (344, -178), (345, -33), (347, 135), (349, 142), (350, 103), (352, 555), (353, 123), (354, 51), (356, 100), (358, 40), (359, -29), (360, 139)],
(7,1,0,2):[(0, 9), (1, 9), (2, 9), (3, 9), (4, 9), (5, 9), (6, 9), (7, 9), (8, 9), (9, -197), (11, 9), (12, 9), (13, 9), (14, -2), (15, 9), (16, 9), (17, 9), (18, 9), (25, -10), (26, 56), (42, -10), (43, 56), (58, -10), (59, 56), (73, -3), (84, 1), (126, -1), (128, 56), (129, 2), (130, -1), (132, 54), (133, 2), (153, 14), (158, 6), (159, -484), (160, 3), (164, -8), (170, 507), (174, -26), (175, -5), (188, -23), (193, -7), (194, -5), (195, -5), (196, -5), (197, -8), (198, 5), (199, 1), (201, 55), (202, 3), (204, 2), (205, 51), (206, 5), (210, -7), (211, -5), (212, -5), (213, -5), (214, -8), (215, 5), (216, 1), (218, 55), (219, 3), (221, 2), (222, 51), (223, 5), (226, -7), (227, -5), (228, -5), (229, -5), (230, -8), (231, 5), (232, 1), (234, 55), (235, 3), (237, 2), (238, 51), (239, 5), (245, 2), (247, 1), (249, -78), (250, -2), (251, 3), (253, -73), (254, -2), (255, 6), (257, 7), (258, 7), (259, 2), (260, 1), (261, 1), (262, 1), (263, -79), (264, -2), (265, 3), (266, 1), (267, -74), (268, -1), (269, 6), (271, 7), (272, 2), (273, 1), (274, 1), (275, 1), (276, -79), (277, -2), (278, 3), (279, 1), (280, -74), (281, -1), (282, 6), (284, 2), (285, 1), (286, 1), (287, 1), (288, -79), (289, -2), (290, 3), (291, 1), (292, -74), (293, -1), (294, 6), (298, 2), (299, 3), (300, -1), (302, 1), (303, 3), (304, -1), (306, -2), (307, -1), (308, -4), (309, 74), (310, -2), (311, -1), (312, -2), (313, 71), (315, -7), (317, 2), (319, -1), (320, 3), (321, 1), (322, -81), (324, 5), (326, 83), (328, 1), (329, -7), (330, -4), (331, -1), (332, -5), (334, 79), (335, -85), (336, -4), (337, -148), (338, -7), (339, -2), (341, -1), (342, -1), (343, -6), (344, 1), (345, -3), (346, 1), (349, -3), (350, 5), (352, 78), (354, -6), (356, 73), (357, -2), (359, -3), (361, 5)]
}
assert set(cases())==set(prices) and len(prices)==7
for c,i,k,e in cases():refined(c,aux(c)[i],k,e,prices[c,i,k,e]);
print("PASS: seven exact vertex-split common domino exclusions.")
