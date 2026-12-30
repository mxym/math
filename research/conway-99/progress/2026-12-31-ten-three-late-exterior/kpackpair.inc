extern vector<array<int,16>>hist33;
bool allCols=false;int colRole;vector<tuple<int,B64>>allMasks;
void record(B64 mask){allMasks.emplace_back(colRole,mask);}
#include "extendpair.inc"
struct BoxE{int b,lo=0,hi=0;bool eq;vector<pair<int,int>>a;};
struct BoxX{int st=0;vector<pair<int,int>>e;}; // 0 free, +1 selected, -1 absent.
long long kpBad=0,kpGood=0,kpForced=0;
bool cutgroups(){
 allMasks.clear();
 for(int t=0;t<(int)grO.size();t++){colRole=t;allCols=true;size_t old=allMasks.size();test33(grO[t]);allCols=false;if(grO[t].must&&int(allMasks.size()-old)<grO[t].num)return false;}
 constexpr int SIZE=34;vector<BoxE>R;vector<BoxX>Q(allMasks.size());
 auto newR=[&](int b,bool e=true){R.push_back({b,0,0,e,{}});return int(R.size())-1;};auto put=[&](int r,int k,int c){R[r].a.emplace_back(k,c);R[r].hi+=c;Q[k].e.emplace_back(r,c);};
 int occ= newR(99-nVS),p4=newR(5-e33/4-sel4),type[60],sg[SIZE],pair_[SIZE][SIZE],resM[SIZE][4],resU[SIZE],res4[SIZE];
 B64 OO=B64(1023)<<8,hit4=0;int U0[SIZE];
 for(int i=0;i<nVS;i++){U0[i]=pc64(n33[i]&OO)/2;if(U0[i]==2)hit4|=B64(1)<<i;}
 for(int j=0;j<(int)grO.size();j++)type[j]=grO[j].must?newR(grO[j].num):-1;
 for(int i=0;i<nVS;i++){sg[i]=newR(14-pc64(n33[i]));int u=10+6*(i>=8&&i<18)-U0[i];for(B64 b=n33[i];b;b&=b-1)u-=U0[ctz64(b)];resU[i]=newR(u);
 if(i>=8&&i<18)res4[i]=newR(2-U0[i]-pc64(n33[i]&hit4));
 for(int j=0;j<i;j++)pair_[j][i]=newR(2-M0[i][j]-pc64(n33[i]&n33[j]));
 for(int j=0;j<4;j++){int b=4+4*mask_v[VS[i]][4+j];for(B64 v=n33[i];v;v&=v-1)b+=mask_v[VS[ctz64(v)]][4+j];resM[i][j]=newR(b);}}
 int TR[SIZE][SIZE][SIZE];memset(TR,-1,sizeof TR);
 for(int k=0;k<(int)Q.size();k++){auto[g,v]=allMasks[k];auto&gg=grO[g];put(occ,k,1);if(type[g]!=-1)put(type[g],k,1);int u=pc64(v&OO)/2;if(u==2)put(p4,k,1);
 for(B64 t=v;t;t&=t-1){int i=ctz64(t);put(sg[i],k,1);if(u)put(resU[i],k,u);if(u==2&&i>=8&&i<18)put(res4[i],k,1);
 for(int j=0;j<4;j++)if(gg.M>>j&1)put(resM[i][j],k,1);
 for(B64 ss=t&(t-1);ss;ss&=ss-1){int j=ctz64(ss);put(pair_[i][j],k,1);
 for(B64 tt=ss&(ss-1);tt;tt&=tt-1){int l=ctz64(tt),&r=TR[i][j][l];if(r==-1)r=newR(1-int(bool(n33[i]&n33[j]&n33[l])),false);put(r,k,1);}
 }}}
 vector<int>todo;vector<char>it(R.size(),0);auto add=[&](int r){if(!it[r]){it[r]=1;todo.push_back(r);}};for(int i=0;i<(int)R.size();i++)add(i);
 while(!todo.empty()){int i=todo.back();todo.pop_back();it[i]=0;auto &r=R[i];if(r.lo>r.b||(r.eq&&r.hi<r.b)){kpBad++;return false;}
 if(r.b-r.lo>=2&&(!r.eq||r.hi-r.b>=2))continue;
 for(auto[k,c]:r.a){if(Q[k].st)continue;int val=0;if(r.lo+c>r.b)val=-1;if(r.eq&&r.hi-c<r.b){if(val==-1){kpBad++;return false;}val=1;}if(!val)continue;kpForced++;Q[k].st=val;
 for(auto[j,w]:Q[k].e){if(val==1)R[j].lo+=w;else R[j].hi-=w;add(j);}}
 }
 kpGood++;return extendedPacking();}
