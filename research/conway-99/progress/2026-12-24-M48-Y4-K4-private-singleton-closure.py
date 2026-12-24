"""Physical 20-station proof: no private ternary word of weight one; standard library."""
from itertools import product,combinations
from collections import Counter
I=range(4);S=[tuple(range(1+3*i,4+3*i))for i in I];P=list(combinations(I,2));DQ={a:13+j for j,a in enumerate(P)};p=0
C=[{p,*[x for j in I if i!=j for x in S[j]],*[x for pa,x in DQ.items()if i in pa]}for i in I]
def branchwords():
 seen=set();W=[]
 for mi in combinations(sorted(C[0]),2):
  for pos in combinations(sorted(C[0]-set(mi)),5):
   w=[0]*19
   for k in C[0]-set(mi):w[k]=1 if k in pos else -1
   if any(sum(w[k]for k in c)%3 for c in C[1:]):continue
   # private sign +, so in anchors +5 and -6
   k=(w[0],*(tuple(sorted(w[v]for v in S[j]))for j in(1,2,3)),*[w[DQ[0,j]]for j in(1,2,3)])
   if k in seen:continue
   seen.add(k);W.append(k)
 return W




PRICES={(1, (-1, -1, 1), (-1, -1, 1), (0, 0, 1), -1, -1, 1):((0, -6), (2, 9), (12, 6), (16, -36), (19, 33), (20, 12), (26, 26), (27, 24), (31, 10), (32, -36), (37, 33), (38, 12), (41, 26), (43, 24), (47, 10), (48, -6), (55, 9), (56, 8), (60, 6), (63, 12), (64, -6), (65, 6), (66, 9), (67, 9), (69, 9), (71, 9), (72, 6), (73, 2), (74, 2), (76, 6), (79, -20), (80, -6), (81, 6), (82, 9), (83, 9), (85, 9), (87, 9), (88, 6), (89, 2), (90, 2), (92, 6), (95, -20), (96, -6), (97, -2), (99, -2), (101, -6), (102, -6), (103, -2), (104, -2), (106, -6), (109, 10), (110, -3), (115, -6), (116, -6), (119, 6), (120, -6), (123, 6), (124, -7), (125, -2), (126, 4), (127, -2), (129, -2), (130, 4), (131, -14), (132, -14), (137, -2), (141, -2), (142, -2), (143, -6), (147, 4), (148, -7), (149, -2), (151, -2), (152, -14), (153, 4), (154, -14), (161, -2), (162, -2), (163, -6), (167, 4), (168, -3), (169, -6), (172, 6), (173, -6), (176, 6), (177, -2), (178, -2), (180, -6), (183, 10), (184, 4), (185, -14), (189, -24), (190, -14), (194, -24), (195, 6), (198, -8), (201, 6)),
(1, (-1, -1, 1), (-1, 0, 0), (-1, 1, 1), -1, -1, 1):((0, -24), (2, 36), (16, -3), (19, 1), (20, 8), (26, 1), (41, 6), (56, 12), (57, -16), (63, -2), (64, -24), (65, 21), (66, 36), (67, 8), (68, 22), (69, 8), (71, 8), (72, 28), (73, -32), (74, 8), (75, -10), (79, -10), (80, -24), (81, 21), (82, 36), (83, 8), (84, 22), (85, 8), (87, 8), (88, 28), (89, -32), (90, 8), (91, -10), (95, -10), (96, -16), (97, -5), (98, -13), (99, -5), (101, -5), (102, -14), (103, 11), (104, -5), (105, 3), (109, 3), (110, -12), (111, -8), (112, -16), (113, -8), (115, -8), (116, -16), (117, 16), (118, -8), (119, 8), (123, 8), (125, -6), (129, -5), (130, 8), (132, 2), (136, 2), (137, -6), (139, -6), (140, -13), (141, 10), (142, -6), (143, 1), (147, 1), (150, -5), (151, 8), (168, -5), (169, 8), (171, 2), (175, 2), (176, -7), (177, 11), (178, -5), (179, 3), (183, 3), (184, 8), (185, -6), (189, -6), (190, 2), (194, 2), (198, -7)),
(1, (-1, -1, 1), (0, 1, 1), (-1, -1, 0), -1, -1, 1):((16, -2712000), (19, 29832000), (20, 9040000), (26, -6336000), (38, 12204000), (41, -17183232), (43, 8136000), (47, 8136000), (55, 18984000), (57, 12656000), (58, 12656000), (63, -21696000), (64, -2712000), (65, 9040000), (67, 29832000), (68, 9040000), (70, 4068000), (73, -6336000), (74, -6336000), (80, -2712000), (81, 9040000), (83, 29832000), (84, 9040000), (86, 4068000), (89, -6336000), (90, -6336000), (97, -19888000), (98, -17183232), (100, 1398375), (105, 1398375), (109, 1398375), (124, -16272000), (125, -19888000), (127, -10848000), (128, 7232000), (130, 7232000), (131, 7232000), (132, -10848000), (136, -10848000), (138, 1398375), (143, 1398375), (147, 1398375), (158, -4068000), (159, 9040000), (161, 9040000), (162, 9040000), (163, -8136000), (167, -8136000), (168, -6336000), (170, -12656000), (171, -12656000), (172, 9040000), (176, 9040000), (184, -12656000), (185, 9040000), (189, 9040000), (190, 9040000), (194, 9040000), (198, -8136000))}
def check(sig,sp):
 pairs=list(combinations(range(4),2));old=[set(range(4))]+[set(range(4))-{j}for j in range(4)for _ in range(3)]+[set(t)for t in pairs]+[{0}]
 E=[[0]*20 for _ in range(20)];e=3
 for i,t in enumerate(pairs):
  j=pairs.index(tuple(sorted(set(range(4))-set(t))))
  if 0 in t and(e>>(t[1]-1))&1:
   E[13+i][13+j]=E[13+j][13+i]=1;E[19][13+j]=E[13+j][19]=1
 bv=E[19][13:19];b=sum(bv);assert b==2
 NG=[[0]*6 for _ in range(20)];NG[0][4:]=[8,6]
 for i in range(1,13):NG[i][(i-1)//3]=4;NG[i][4:]=[4,6]
 for i,t in enumerate(pairs):
  ee=sum(E[13+i][:19])
  for k in set(range(4))-set(t):NG[13+i][k]=4-ee
  NG[13+i][4:]=[4+ee,2]
 for j in range(1,4):NG[19][j]=4-sum(bv[k]for k,t in enumerate(pairs)if j in t)
 NG[19][4:]=[b,2]
 for j in range(20):NG[j][0]-=E[j][19];assert sum(NG[j])+sum(E[j])==14
 signs=[1]+[0]*3+list(sig[1])+list(sig[2])+list(sig[3])+list(sig[4:])+[0,0,0]+[1]
 assert (signs.count(1),signs.count(-1))==(6,6)
 gr=[[0]]
 for j in range(4):
  for a in (-1,0,1):
   z=[k for k in range(1+3*j,4+3*j)if signs[k]==a]
   if z:gr.append(z)
 gr.extend([k]for k in range(13,20));ng=len(gr);sg=[signs[g[0]]for g in gr];ci=[[k for k,g in enumerate(gr)if j in old[g[0]]]for j in range(4)]
 deg=[[sum(NG[x][p]for x in g)for g in gr]for p in range(6)];P=[[sum(E[x][a]for a in g)for g in gr]for x in range(20)];sz=[8,9,9,9,20,24]
 tar=[q for j in range(6)for q in (sz[j],*deg[j])];QD=[]
 for i in range(ng):
  for j in range(i,ng):
   if i==j and len(gr[i])==1:continue
   tar.append(sum(14 if a==b else 2-E[a][b] for a in gr[i]for b in gr[j])-sum(x[i]*x[j]for x in P));QD.append((i,j))
 yy=[0]*len(tar)
 for i,v in sp:yy[i]=v
 cost=sum(i*j for i,j in zip(tar,yy));best=None;nn=0
 for j in range(6):
  opts=[(0,)if j<4 and j in old[g[0]]else range(len(g)+1)for g in gr]
  lin=yy[j*(ng+1)+1:(j+1)*(ng+1)];qrs=[(a,b,s)for (a,b),s in zip(QD,yy[6*(ng+1):])if s]
  for H in product(*opts[:-7]):
   di=sum(H)
   if j<4 and di>2 or j==4 and(di==0 or di==1 and H[0]==0 or di>4)or j==5 and not 2<=di<=4:continue
   for Q in product(*opts[-7:]):
    t=H+Q
    if sum(a*b for a,b in zip(t,sg))%3:continue
    G=[4*(k!=j)-sum(t[i]for i in ci[k])for k in range(4)];o=di+(2 if j<5 else -2);ex=14-di-sum(Q)-sum(G)-o
    if any(v<0 or v>sz[k]-(j==k)for k,v in enumerate(G+[ex,o])):continue
    nn+=1;value=yy[j*(ng+1)]+sum(a*b for a,b in zip(t,lin))+sum(s*t[a]*t[b]for a,b,s in qrs)
    if best is None or best<value:best=value
 gap=cost-79*max(0,best);print('named profile',sig,'columns',nn,'strict integer gap',gap,flush=True);assert gap>0
 return nn,gap
ss=sorted(z for z in branchwords()if z[0]==1 and z[-3:]==(-1,-1,1)and z[1]<=z[2]);assert set(ss)==set(PRICES)and len(ss)==3
assert sorted(check(z,PRICES[z])for z in ss)==[(3907,108362590),(3979,54),(4014,24)]
print('All cases eliminated.')