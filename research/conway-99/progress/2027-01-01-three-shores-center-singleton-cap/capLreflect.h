// ALL R positives and negatives are present by the time this runs.
U reflP=0,reflN=0,reflEdge=0;
bool reflectCheck(U G[],int N){
 U Rm=Rn|bits(n0,N), UU=bi(N)-1;
 reflP=reflN=reflEdge=0;
 int es=0;for(U a=Rp;a;a&=a-1)if(G[at(a)]&Rp){reflEdge|=bi(at(a));es++;}
 if(es!=0&&es!=2)return false;
 for(U t=Rm;t;t&=t-1){int i=at(t);if(pc(G[i]&Rm)>1)return false;}
 if(!es)return true;
 int i=at(reflEdge),j=at(reflEdge&(reflEdge-1));
 if(pc(G[i]&G[j]&Rm)!=1)return false;
 for(int h=0;h<N;h++){
   int b=(reflEdge>>h&1)*3-pc(G[h]&reflEdge)-int(Rp>>h&1)+int(Rm>>h&1);
   if(b>1||b< -1)return false;
   if(b==1)reflP|=bi(h);if(b== -1)reflN|=bi(h);
 }
 if(pc(reflP)!=6)return false; // exactly four R-negative misses of u,v
 for(U a=reflP;a;a&=a-1){int h=at(a);if(pc(G[h]&reflP)!=int(reflEdge>>h&1))return false;}
 for(U a=reflN;a;a&=a-1){int h=at(a),d=pc(G[h]&reflP)-2;if(d<0||d>1||pc(G[h]&reflN)>d)return false;}
 return true;
}
bool reflectRow(U v){
 if(!reflEdge||!(v&reflEdge))return true; // outside original 41/43, all are R-zero
 if(pc(v&reflEdge)!=1)return false;
 int d=pc(v&reflP)-2;return 0<=d&&d<=1&&pc(v&reflN)<=d;
}
