"""
# Three short coupons force all exception pairs matched in e222 / delta=1

Fix the actual central triangle and the e=(2,2,2), delta=1 native A2 inventory as in d14cde4d. Use 22 colors: three singleton roots T_i; six singleton private exceptions X_i^±; six ordinary private classes P_i^± of size five; six nonzero far classes F_i^± of sizes two and one; and the 51 zero far vertices Z. With cyclic subscripts, centers/registers b∈Z^3 take b(T_i)=b(Z)=0, b_i(X_i^s)=−2s and the two other b coordinates s, b(P_i^s)=s(e_{i+1}−e_{i+2}), and b(F_i^s)=2s(e_{i+1}−e_{i+2}). Let d_i=(3I−A)e_{p_i} and let the six columns f_i^±=(d_j+d_k±b_i)/2, each a genuine native 123. Define q_i=1 iff X_i^+ and X_i^− are adjacent. Cyclic axis rotations are true symmetries preserving all sign counts and delta; they act transitively on three-bit patterns of a given weight, so only 000,001,011 need be ruled out.

Enumerate each possible integer vector h of counts of neighbors of a vertex by the 22 colors, recording its root color r. The color sizes are upper bounds (exclude the vertex itself). A root has its two root neighbors and its entire private chamber; any other vertex sees just its defining root if private and none if far. It has exactly one neighbor in each of the three private chambers if private, two in each if far, by the unique-triangle and two-common-neighbor axioms. Remaining degree goes to the far classes, to total degree 14. Enforce the assumed q on each of the corresponding exceptional rows. Apply h·b=−4 b(r), the exact center eigen-equation. Outside the two primary root vertices, no other edge may join positives of the same f; each negative point of any f sees at most one negative neighbor (its negative edges are a matching). The verifier incorporates only these necessary conditions, so independence of the choices of vertex profiles is not presumed.

For an actual graph the nonnegative integer multiplicities x_{r,h} obey: color masses n_j, edge reciprocity between any two colors, and sum_{r,h} x[h_j(h_k−[j=k])+[r=j]h_k]=2 n_j(n_k−[j=k]). This follows by counting common neighbors and replacing one common neighbor by one adjacency on an adjacent pair; for j=k both sides count ordered distinct pairs. Three distinct physical singleton vertices have at most one common neighbor: two such common neighbors would have at least three common neighbors. Also any pair in prescribed far classes has at most one common witness in each given private chamber, since two witnesses would share those two far points and their root. These give the nonnegative upper-bound rows, including the factor n_j(n_j−1) for a repeated far color.

Writing equality rows Rx=v and inequality rows Ux<=u, each fixed sparse price y is unrestricted on R, nonnegative on U, has y^T[R;U]>=0 on every column, and y·(v,u)<0. Hence no even real nonnegative x exists for a q pattern with a zero. Verification uses fixed signed integer arithmetic with an explicit overflow guard and no LP solver. The all-one pattern is NOT excluded; this small invariant is independent of the separate 176-core enumeration and does not require labeling the nine far sites.
Independent verification: executed the complete script and obtained the stated strictly negative integer RHS values; no optimizer was used.
"""
from itertools import combinations,combinations_with_replacement,product
import numpy as np
from scipy.sparse import csr_matrix,vstack

def coarse(e,d,qs,full=False):
 I=range(3);tags=[('T',i,0)for i in I]+[('X',i,s)for i in I if e[i]for s in [1,-1]]+[('P',i,s)for i in I for s in [1,-1]]+[('F',i,s)for i in I for s in [1,-1]]+[('Z',0,0)]
 M=len(tags);id={c:j for j,c in enumerate(tags)};NQ=np.array([1 if t in('T','X') else 6-e[i]//2 if t=='P' else (4-sum(e)//2+e[i]+s*d)//2 if t=='F' else 48+sum(e)//2 for t,i,s in tags],int)
 assert sum(NQ)==99
 gg=np.array([i if t in ('X','P')else 3 if t!='T'else -i-1 for t,i,s in tags])
 B=np.array([([s if j!=i else -2*s for j in I]if t=='X'else [0 if j==i else s*(1 if j==(i+1)%3 else -1)*(2 if t=='F' else 1)for j in I]if t in('P','F')else [0,0,0])for t,i,s in tags])
 D=np.array([[(3 if g==-1-j else -1)if g<0 else -int(g==j)for j in I]for g in gg]);F=np.array([(D[:,(i+1)%3]+D[:,(i+2)%3]+s*B[:,i])//2 for i in I for s in [1,-1]]).T
 R=[];RT=[]
 for rx,(ty,ix,sx)in enumerate(tags):
  if ty=='T':
   w=np.zeros(M,int);w[:3]=1;w[rx]=0;w[gg==ix]=NQ[gg==ix];R.append(w);RT.append(rx);continue
  root=np.zeros(M,int);avail=NQ.copy();avail[rx]-=1
  if ty in ('X','P'):root[ix]=1
  for j in range(3,M-1):
   if np.any((F[rx]==1)&(F[j]==1)):avail[j]=0
  opts=[]
  for g in I:
   ips=np.flatnonzero(gg==g);cap=1 if ty in ('X','P')else 2;optsG=[]
   for aa in product(*[range(1+min(avail[j],cap))for j in ips]):
    if sum(aa)!=cap:continue
    rr=np.zeros(M,int);rr[ips]=aa
    if ty=='X'and g==ix and rr[id['X',g,-sx]]!=qs[ix]:continue
    optsG.append(rr)
   opts.append(optsG)
  ff=np.flatnonzero(np.array([t=='F'for t,i,s in tags]))
  OF=[]
  for tup in product(*(range(1+avail[j])for j in ff)):
   q=np.zeros(M,int);q[ff]=tup;q[-1]=14-root.sum()-(3 if ty in('X','P')else 6)-sum(tup)
   if q[-1]<0:continue
   OF.append(q)
  if not OF:return 'empty',tags[rx]
  OF=np.array(OF,int);parts={}
  for j,r in enumerate(OF):parts.setdefault(tuple(r@B),[]).append(j)
  printEnd=False
  for a,b,c in product(*opts):
   z=root+a+b+c;key=tuple(-4*B[rx]-z@B);inds=parts.get(key)
   if not inds:continue
   H=z+OF[inds];ok=np.all((H@(F==-1))[:,F[rx]==-1]<=1,axis=1)
   # every positive matched source has at most one positive neighbor; holds for fixed root pair by construction
   H=H[ok]
   if len(H):R.extend(H);RT.extend([rx]*len(H))
 C=np.asarray(R,np.int16);rt=np.array(RT);n=len(rt)
 rows=[];vv=[];uu=[];uv=[]
 for j in range(M):rows.append((rt==j).astype(int));vv.append(NQ[j])
 for j,k in combinations(range(M),2):rows.append((rt==j)*C[:,k]-(rt==k)*C[:,j]);vv.append(0)
 for j,k in combinations_with_replacement(range(M),2):rows.append(C[:,j]*(C[:,k]-int(j==k))+(rt==j)*C[:,k]);vv.append(2*NQ[j]*(NQ[k]-int(j==k)))
 X=[i for i,x in enumerate(tags)if x[0]in('T','X')]+[i for i,x in enumerate(tags)if x[0]=='F' and NQ[i]==1]
 for x in combinations(X,3):uu.append(C[:,x[0]]*C[:,x[1]]*C[:,x[2]]);uv.append(1)
 # Must have at most one private witness in one T chamber of any pair of distinct far sites (within chamber, all sites already share its root).
 # Actually two far sites can see two same private witnesses if those two have both far sites and their anchor, hence would share three.
 for j,k in combinations_with_replacement(ff,2):
  for g in I:
   uu.append((gg[rt]==g)*C[:,j]*(C[:,k]-int(j==k)));uv.append(NQ[j]*(NQ[k]-int(j==k)))
 R=csr_matrix(np.array(rows,np.int16));v=np.array(vv);U=csr_matrix(np.array(uu,np.int16));u=np.array(uv)
 return R,v,U,u,tags


import json
def frozen(label,tab):
 R,v,U,u,tags=coarse((2,2,2),1,tuple(label));Q=vstack([R,U],format='csr').astype(np.int64);rhs=np.r_[v,u]
 assert len(set(j for j,x in tab))==len(tab) and all(0<=j<len(rhs)for j,x in tab)
 y=np.zeros(len(rhs),dtype=np.int64)
 for j,c in tab:y[j]=c
 assert all(y[len(v):]>=0)
 bound=max(int(abs(Q).sum(0).max()),sum(abs(int(j))for j in rhs))*max(abs(int(k))for j,k in tab);assert bound<2**63
 assert min(Q.T@y)>=0 and rhs@y<0
 print('VERIFIED',label,'colors',len(tags),'columns',Q.shape[1],'nonzero prices',len(tab),'min column',int(min(Q.T@y)),'rhs',int(rhs@y))

for label,tab in [[[0,0,0],[[0,1695],[2,-7572],[4,2357],[16,-3531],[18,1055],[20,2630],[22,-885],[24,5935],[46,-1831],[47,-3186],[67,1670],[68,-2007],[83,-1354],[85,-309],[87,514],[89,98],[92,1262],[94,641],[96,215],[101,-74],[103,741],[104,808],[107,2472],[108,76],[111,759],[118,1849],[121,1719],[122,-1518],[124,2014],[129,3880],[134,-1709],[135,3777],[137,-1346],[140,4005],[142,-4288],[144,3511],[145,-2434],[149,2282],[152,1386],[153,-383],[160,623],[163,-655],[164,2014],[166,-868],[168,615],[171,-1865],[173,2069],[178,-961],[191,-840],[201,-748],[212,560],[214,-301],[220,287],[223,324],[229,924],[233,-604],[256,-1782],[257,1130],[258,3530],[259,236],[260,852],[261,-542],[262,198],[265,-1360],[269,1481],[270,-495],[271,562],[272,1158],[273,-2158],[274,53],[277,-1469],[278,1324],[279,3097],[280,-1626],[281,335],[282,2370],[284,-126],[285,1774],[287,444],[290,1812],[291,-341],[292,-354],[293,827],[294,-1942],[295,-124],[297,-329],[298,464],[299,3116],[300,379],[301,-397],[302,225],[303,-646],[306,-1795],[307,55],[309,-401],[310,1406],[312,-259],[314,-1603],[315,-116],[317,86],[318,510],[319,-828],[320,-336],[321,-270],[324,-877],[326,-121],[328,706],[329,256],[330,177],[331,-171],[332,76],[333,176],[334,51],[336,-245],[337,-175],[338,140],[339,382],[340,-10],[346,503],[347,-147],[348,-254],[349,261],[350,-38],[351,-202],[352,-45],[354,2226],[355,541],[356,1280],[357,468],[359,1283],[362,972],[363,-886],[364,-134],[365,572],[366,-1162],[367,-978],[368,-312],[369,-451],[371,-350],[372,430],[373,-563],[375,771],[379,-770],[380,775],[381,323],[382,-367],[383,293],[384,-641],[385,-130],[387,-86],[390,616],[393,199],[394,207],[395,-222],[396,-606],[397,733],[398,-58],[399,-215],[400,117],[408,-590],[409,469],[410,-20],[411,-86],[412,234],[413,-644],[414,49],[415,-37],[418,385],[420,70],[421,717],[422,-153],[423,-283],[424,136],[425,-98],[427,-74],[428,-123],[429,-618],[431,-107],[433,594],[438,-51],[443,359],[444,-102],[447,-34],[449,-438],[450,-126],[451,-508],[452,-672],[456,313],[458,-288],[461,-155],[463,-97],[464,179],[466,343],[468,-157],[469,225],[470,240],[473,-102],[475,-306],[477,51],[478,357],[479,-653],[480,-419],[481,493],[482,-246],[483,600],[486,513],[487,-550],[488,98],[489,-53],[490,-55],[491,320],[492,-662],[493,114],[494,241],[497,228],[498,74],[499,74],[500,133],[501,-38],[502,87],[504,168]]],[[0,0,1],[[0,-23210],[2,-385],[4,1903],[22,19650],[24,5224],[46,-2270],[47,15971],[83,-2785],[85,-517],[87,241],[89,2115],[92,962],[94,2022],[96,-3480],[97,-1007],[101,-2832],[103,-653],[104,-216],[107,3422],[108,-1266],[111,1069],[112,764],[115,1036],[121,378],[122,1459],[124,-127],[126,1412],[129,3613],[131,-1494],[134,202],[135,1917],[137,-1186],[140,-1005],[142,159],[144,5016],[145,4121],[149,2076],[152,538],[153,805],[154,1693],[163,1333],[164,4709],[166,-3116],[167,-5906],[172,184],[191,583],[194,-999],[196,1724],[199,-1392],[211,-1000],[214,3162],[215,-3346],[220,-1486],[221,2806],[225,-2007],[226,1777],[231,-92],[232,-1171],[233,365],[239,526],[242,-6],[243,-2069],[249,-1275],[252,-7],[256,-1680],[257,986],[258,42],[259,-1553],[260,1105],[261,949],[262,834],[264,-2971],[268,590],[269,670],[270,-1088],[271,4431],[272,2692],[273,-2429],[274,-118],[277,-1351],[278,2798],[279,2614],[280,-4184],[281,-2233],[282,2577],[284,146],[285,175],[289,-867],[290,3923],[291,505],[292,2333],[293,2979],[294,467],[297,-243],[298,-548],[299,2863],[300,-245],[302,-3154],[303,-17],[306,1458],[308,-248],[309,-367],[310,-440],[311,234],[312,300],[313,1576],[314,-893],[317,-256],[318,351],[319,823],[320,-207],[321,230],[325,555],[328,-256],[329,234],[330,136],[331,-1352],[332,-42],[333,560],[334,141],[336,-225],[337,-422],[338,569],[339,-809],[341,-405],[343,-79],[346,275],[347,-606],[348,-681],[349,1077],[350,537],[351,-194],[352,114],[354,-411],[355,589],[356,641],[359,470],[361,589],[363,-175],[364,-204],[365,-77],[366,61],[367,-1],[368,-29],[369,-197],[371,372],[372,567],[375,149],[378,492],[379,3],[380,-502],[381,575],[382,121],[383,-431],[384,645],[385,-106],[387,-549],[388,-40],[391,423],[392,-1798],[394,3],[395,-199],[396,-376],[397,1738],[398,382],[399,-515],[402,-52],[405,1],[407,1844],[408,-249],[409,611],[410,588],[411,-1420],[412,-828],[413,757],[415,-102],[420,126],[421,-364],[425,387],[427,106],[428,-104],[430,-52],[434,47],[436,-784],[438,510],[439,167],[441,419],[443,-664],[448,257],[449,169],[455,-636],[457,922],[460,-182],[461,-836],[464,224],[466,587],[469,66],[470,974],[475,-394],[476,247],[477,-38],[478,-101],[479,28],[480,83],[481,786],[482,379],[483,-500],[484,-17],[486,623],[487,-1309],[488,-417],[489,556],[490,113],[491,393],[492,-1789],[493,-625],[494,887],[495,144],[497,799],[498,-1345],[499,-199],[500,65],[501,-479],[502,-100],[504,-38],[505,-13]]],[[0,1,1],[[0,-3186],[2,-3747],[4,-1779],[16,-1125],[18,86],[20,-200],[22,5119],[24,2791],[46,630],[68,-23],[87,1399],[89,-229],[91,-331],[92,-321],[94,188],[96,68],[97,828],[104,1264],[106,-147],[107,-253],[108,-252],[111,320],[112,335],[115,-17],[118,44],[121,2355],[122,472],[123,512],[124,48],[126,31],[128,33],[131,-77],[134,48],[135,4552],[137,-73],[138,-142],[140,4],[144,-60],[145,20],[149,4792],[152,-48],[153,87],[154,94],[159,-67],[160,57],[163,1941],[164,-57],[166,-51],[167,42],[168,70],[171,64],[172,-110],[178,-240],[197,326],[210,83],[213,32],[214,-37],[215,87],[216,30],[220,33],[222,-120],[225,-108],[250,-140],[252,-32],[256,-678],[257,-654],[258,2172],[259,225],[260,141],[261,1795],[262,-490],[269,3981],[270,1690],[271,-79],[272,1799],[273,-175],[274,-401],[277,114],[278,136],[279,576],[282,-11],[283,304],[285,100],[287,107],[289,-237],[290,58],[291,-118],[292,-112],[294,-223],[297,-149],[298,154],[299,364],[302,269],[303,-77],[305,242],[307,220],[309,-333],[310,249],[312,-212],[313,130],[314,-310],[315,22],[317,-44],[318,-29],[319,15],[320,-25],[321,8],[325,-70],[326,-48],[328,11],[329,1],[331,-1],[332,-12],[333,56],[334,81],[336,59],[337,26],[338,-7],[339,8],[340,-51],[342,24],[345,-35],[346,-13],[347,32],[348,-51],[349,14],[351,-36],[352,62],[354,-84],[355,-84],[356,40],[360,-53],[362,-67],[363,-59],[364,77],[365,40],[366,-53],[368,-133],[369,-9],[371,94],[372,-58],[374,45],[378,50],[379,128],[380,-101],[381,-24],[382,53],[383,-43],[384,59],[385,27],[387,-119],[389,45],[390,-16],[393,14],[394,40],[395,-14],[396,-6],[397,-5],[398,-41],[399,56],[400,9],[402,41],[404,-3],[407,-114],[408,-156],[409,120],[411,-65],[412,61],[413,-162],[414,-32],[415,-56],[418,-72],[420,19],[422,30],[426,51],[427,86],[428,-45],[433,52],[435,-48],[436,62],[437,8],[439,83],[440,12],[443,-28],[447,-6],[449,-75],[451,-22],[454,51],[455,12],[456,40],[458,-22],[460,28],[461,36],[463,-98],[464,77],[466,-66],[468,-96],[469,-28],[470,-7],[473,-20],[478,100],[479,-103],[481,110],[482,-21],[483,204],[484,41],[486,-2],[487,-38],[488,43],[489,-123],[490,-53],[491,-8],[492,35],[493,52],[494,-21],[495,-18],[497,-50],[498,132],[499,11],[500,-16],[501,-1],[502,-28],[504,37],[505,-14],[550,137]]]]:frozen(label,tab)
