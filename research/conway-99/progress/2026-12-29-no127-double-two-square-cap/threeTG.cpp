#include <bits/stdc++.h>
using namespace std;using ll=unsigned long long;using B=__uint128_t;
int pc(B b){return __builtin_popcountll((ll)b)+__builtin_popcountll((ll)(b>>64));}
int par[6][3]; B one(int i){return B(1)<<i;}int tags[14][14];
struct R{B row,field,cut;int x,t;};
struct Site{vector<R>V;array<vector<ll>,66> cols;};
struct Frame{int l[14],r[14];Site site[12];int uid(int a,int b){return tags[a][b];}
Frame(vector<int>parts){
 int k=0;for(int i=0;i<14;i++)l[i]=i<12?(i^1):25-i;
 for(auto s:parts){for(int i=k;i<k+s;i++)r[i]=k+(i-k+s+(i%2?1:-1))%s;k+=s;}
 for(int i=0;i<12;i++){auto&site0=site[i];
 for(int mask=0;mask<4096;mask++)if(__builtin_popcount(mask)==5 && ((mask>>i)&1)&&((mask>>l[r[i]])&1)&&((mask>>r[l[i]])&1)){
 bool ok=true;vector<int>X,U,O;int xbar=0;for(int j=0;j<12;j++)if(mask>>j&1){if((mask>>l[j]&1)||(mask>>r[j]&1)){ok=false;break;}X.push_back(j);if(j!=i)U.push_back(j);xbar|=1<<l[j];}if(!ok)continue;
 for(int k=0;k<12;k++)if(!((mask|xbar)>>k&1))O.push_back(k);assert(O.size()==2);B cut=0;for(int u:U)cut|=one(uid(13,u))|one(uid(i,u));
 vector<int>Y;for(int v=0;v<12;v++)if((xbar>>v&1)&&v!=r[i])Y.push_back(v);Y.push_back(12);sort(Y.begin(),Y.end());assert(Y.size()==5);int initial_count=site0.V.size();
 do{B base=one(uid(13,r[i]));bool good=true;int tau=-1;for(int j=0;j<5;j++){if(l[X[j]]==Y[j]){good=false;break;}base |= one(uid(X[j],Y[j]));if(Y[j]==12)tau=X[j];}if(!good)continue;assert(tau>=0);
 for(int jj=1;jj<=3;jj++){vector<int>rem;for(int j=1;j<=3;j++)if(j!=jj)rem.push_back(U[j]);B aa=base|one(uid(U[0],U[jj]))|one(uid(rem[0],rem[1]));for(int ss=0;ss<16;ss++)if(__builtin_popcount(ss)==2){B row=aa;for(int j=0;j<4;j++)row|=one(uid(O[ss>>j&1],l[U[j]]));
 int rowId=site0.V.size();site0.V.push_back({row,aa|cut,cut,mask,tau});
 vector<int>eligible;for(int b=0;b<66;b++)if((row>>b)&1)eligible.push_back(b);
 if((rowId&63)==0){for(auto&c:site0.cols)c.push_back(0);}for(int k:eligible)site0.cols[k].back()|=1ull<<(rowId&63);
 }} }while(next_permutation(Y.begin(),Y.end()));assert(site0.V.size()==initial_count+954);
 }}
}};
using A39=array<ll,39>;
#include "prank.hpp"

struct LO {
 int site[37];Proj pr;
 LO(const int*q,const int*d,const B*a){int v[39]={98,13,12};for(int i=0;i<12;i++){v[3+i]=i;v[15+i]=q[i];v[27+i]=d[i];}
 A39 g{};for(int j=0;j<39;j++)for(int k=0;k<39;k++)if(a[v[j]]&one(v[k]))g[j]|=1ull<<k;for(int k=0;k<37;k++)site[k]=v[k+2];pr.init(g);}
 struct F{long long row[37];int c[37];B p,n;long long b;};
 F init(B p,B n){F f{};f.p=p;f.n=n;
 for(int k=0;k<37;k++)f.c[k]=2+9*(int(bool(p&one(site[k])))-int(bool(n&one(site[k]))));
 if(!pr.null(f.c)){f.b=-1;return f;}for(int j=0;j<37;j++)for(int k=0;k<37;k++)f.row[j]+=pr.d[j][k]*f.c[k];
 f.b=bil(f,f);return f;}
 long long bil(const F&f,const F&g){long long n=0;for(int j=0;j<37;j++)n+=f.row[j]*g.c[j];
 long long v=pc(f.p&g.p)+pc(f.n&g.n)-pc(f.p&g.n)-pc(f.n&g.p);return (9*v-44)*pr.h*pr.h-7*n;}
 bool psd(vector<F*>&vset){const int n=vset.size();long long g[6][6]{};double k[6][6]{},v[6][6]{};for(int i=0;i<n;i++){v[i][i]=1.;for(int j=0;j<n;j++)k[i][j]=g[i][j]=bil(*vset[i],*vset[j]);}
 for(int sweep=0;sweep<8;sweep++)for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
 double off=k[i][j];if(abs(off)<1e-7)continue;double a=0.5*atan2(2*off,k[j][j]-k[i][i]);double c=cos(a),s=sin(a);
 for(int h=0;h<n;h++){double x=k[h][i],y=k[h][j];k[h][i]=c*x-s*y;k[h][j]=s*x+c*y; x=v[h][i];y=v[h][j];v[h][i]=c*x-s*y;v[h][j]=s*x+c*y;}
 for(int h=0;h<n;h++){double x=k[i][h],y=k[j][h];k[i][h]=c*x-s*y;k[j][h]=s*x+c*y;}}
 for(int i=0;i<n;i++)if(k[i][i]<1.e-4){long long w[6];for(int j=0;j<n;j++)w[j]=llround(65536*v[j][i]);__int128 f=0;for(int j=0;j<n;j++)for(int t=0;t<n;t++)f+=(__int128)w[j]*w[t]*g[j][t];if(f<0)return false;}return true;}
};
#include "transfer.inc"
map<vector<int>,unique_ptr<Frame>> caches;
int main(int argc,char**argv){int stop=argc>=2?atoi(argv[1]):100,skip=argc>=3?atoi(argv[2]):0;
 int idx=0; // first 60 nonmate pairs among the twelve tips, then pairs with the other root and the cap
 for(int j=0;j<14;j++)for(int i=0;i<j;i++)if((i<12?(i^1):25-i)!=j)tags[i][j]=tags[j][i]=idx++;assert(idx==84);
 int nx=0;array<int,3>q={0,1,2};do{copy(q.begin(),q.end(),par[nx++]);}while(next_permutation(q.begin(),q.end()));
 int key,aa,bb;ll um,vm;long long count=0,activekeys=0,goodpairs=0,gross=0;int wins=0;map<int,int>hist;
 while(cin>>key>>um>>vm>>aa>>bb){count++;if(count<=skip)continue;if(count>stop+skip)break;
 vector<int>U[4],V[4];for(int i=0;i<36;i++){int z=(i/6/3)*2+i%6/3;if(um>>i&1)U[z].push_back(i);if(vm>>i&1)V[z].push_back(i);}
 int lm[12],rm[12],uc[12],vc[12];
 for(int h=0;h<2;h++){int prm[4],w=h?bb:aa;for(int j=3;j>=0;j--){prm[j]=w%6;w/=6;}
 int vp[6],rv[6],uv[6];for(int j=0;j<6;j++){int ix=j/3?3-h:h;uc[h*6+j]=U[ix][j%3];vp[j]=V[ix][j%3];}
 for(int j=0;j<3;j++){lm[6*h+j]=6*h+3+par[prm[0]][j];lm[lm[6*h+j]]=6*h+j;
 rv[j]=3+par[prm[1]][j];rv[rv[j]]=j;uv[j]=3+par[prm[2]][j];uv[j+3]=par[prm[3]][j];}
 for(int j=0;j<6;j++){vc[h*6+j]=vp[uv[j]];int k=find(uv,uv+6,rv[uv[j]])-uv;assert(k<6);rm[h*6+j]=h*6+k;}}
 vector<vector<int>> cyc;int seen=0;
 for(int j=0;j<12;j++)if(!((seen>>j)&1)){cyc.emplace_back();int t=j;do{auto&c=cyc.back();c.push_back(t);seen|=1<<t;t=(c.size()%2?lm:rm)[t];}while(t!=j);}
 sort(cyc.begin(),cyc.end(),[](auto&a,auto&b){return a.size()!=b.size()?a.size()>b.size():a<b;});
 vector<int>parts,ind;for(auto&c:cyc){parts.push_back(c.size());ind.insert(ind.end(),c.begin(),c.end());}if(!caches.count(parts))caches[parts]=make_unique<Frame>(parts);auto &f=*caches[parts];
 vector<int>dh[12];int dt[12],vcell[12],ucell[12];
 for(int i=0;i<12;i++){int k=ind[i];ucell[i]=uc[k];vcell[i]=vc[k];dh[uc[k]/6].push_back(i);dh[6+uc[k]%6].push_back(i);assert(ind[f.l[i]]==lm[k]&&ind[f.r[i]]==rm[k]);}
 B alldark=0;for(int i=0;i<12;i++){assert(dh[i].size()==2);dt[i]=tags[dh[i][0]][dh[i][1]];alldark|=one(dt[i]);}assert(pc(alldark)==12);
 // Realize all 99 site labels relative to p: near 0..13, far 14+tag and p=98.
 B adjH[99]{},full[15]{};const B all=(one(99)-1),near=one(14)-1;int qid[12],did[12],namedList[39],nt=0;
 for(int n=0;n<14;n++)namedList[nt++]=n;namedList[nt++]=98;
 for(int i=0;i<12;i++){qid[i]=14+tags[13][i];did[i]=14+dt[i];namedList[nt++]=qid[i];namedList[nt++]=did[i];}assert(nt==39);
 B named=near|one(98);for(int i=0;i<12;i++)named|=one(qid[i])|one(did[i]);
 auto edge=[&](int a,int b){adjH[a]|=one(b);adjH[b]|=one(a);};
 for(int j=0;j<14;j++){edge(98,j);edge(j,f.l[j]);for(int k=0;k<j;k++)if(f.l[k]!=j){edge(14+tags[k][j],k);edge(14+tags[k][j],j);}}
 for(int j=0;j<12;j++){edge(qid[j],qid[f.r[j]]);edge(qid[j],did[vcell[j]/6]);edge(qid[j],did[6+vcell[j]%6]);}
 for(int h=0;h<12;h++)for(int j=0;j<h;j++)if(j/6==h/6&&(j%6<3)!=(h%6<3)&&j%3!=h%3)edge(did[j],did[h]);
 B oriented[4][2]{}; // positive,negative for four 121, all supported on named.
 for(int t=0;t<4;t++){auto&P=oriented[t][0];auto&N=oriented[t][1];P=one(98)|one(13);N=one(12);int ring=t/2,sg=t%2;
 auto negTip=[&](int code){return ((ring?code%6:code/6)<3)^sg;};
 for(int i=0;i<12;i++){if(negTip(ucell[i]))N|=one(i);if(negTip(vcell[i]))N|=one(qid[i]);}
 for(int h=0;h<6;h++){if((h<3)^sg)P|=one(did[6*ring+h]);else N|=one(did[6*ring+h]);}
 assert(pc(P)==5&&pc(N)==16);
 for(int k=0;k<nt;k++){int h=namedList[k];int r=!!(P&one(h))-!!(N&one(h));assert(pc(adjH[h]&P)-pc(adjH[h]&N)==-4*r-2);}
 }
 // Generic short neutral / one-charge difference tests. No true 127,016,026 but true 018 is allowed.
 auto check=[&](B p,B n,B p2,B n2,int q){int norm=pc(p)+pc(n)+4*(pc(p2)+pc(n2));
 if(q==0){if(norm>0&&(norm<14||norm==16))return false;if(norm<=24&&(p2||n2))return false;if(norm==26&&!p2&&!n2)return false;
 if(norm==14||norm==18){for(int k=0;k<nt;k++){int h=namedList[k];if((p&one(h))&&(adjH[h]&p)||(n&one(h))&&(adjH[h]&n))return false;}}}
 else if(q==1){if(norm<21||norm==25&&p2||norm==27&&!p2&&!n2||norm==21&&(p2||n2))return false;
 // A +2 on 125 would translate to neutral16, absent; nonunit charges require actual integral products.
 }
 return true;
 };
 // For the full negative sets both positive supports are entirely among the named sites.
 unique_ptr<LO> ext;map<pair<int,int>,pair<LO::F,LO::F>>sign;
 auto valid=[&](int i,const R&s,B &Wneg,B&Vneg){
 B Wpos=one(98)|one(qid[i]),Vpos=one(13)|one(i);Wneg=(near & ~(one(13)|B(s.x)))|(s.field<<14);
 B qnbr=(s.row<<14)|one(13)|one(i);
 Tvec tx[2];if(!transfers(oriented,adjH,namedList,Wpos,Wneg,qnbr,qid[i],tx))return false;
 B roots=Wpos|Vpos,neighbors[4]={adjH[98],adjH[13],adjH[i],qnbr};B seen=0,twice=0,three=0;
 for(B m:neighbors){three|=twice&m;twice|=seen&m;seen|=m;}
 if(three&~roots)return false;B once=seen&~twice&~roots;twice&=~roots;
 if((twice&~Wneg)||(Wneg&~(once|twice)))return false;
 Vneg=twice|(once&~Wneg);assert(pc(Wneg)==24&&pc(Vneg)==24);
 for(int k=0;k<nt;k++){int h=namedList[k];B a=(h==qid[i]?qnbr:adjH[h]);B m=one(h);
 for(int t=0;t<2;t++){B neg=t?Vneg:Wneg,pos=t?Vpos:Wpos;int r=!!(pos&m)-!!(neg&m);
 int actualTarget=4*r+4+pc(a&pos),seen=pc(a&neg);
 if(seen>actualTarget || seen+14-pc(a)<actualTarget)return false;}}
 for(int k=0;k<4;k++){B P=oriented[k][0],N=oriented[k][1];
 for(int t=0;t<2;t++){B wn=t?Vneg:Wneg,wp=t?Vpos:Wpos;
 B only=~(wn|wp),yo=~(P|N);B z=wp&N,zz=wn&P;
 if(!check((wp&yo)|(N&only),(wn&yo)|(P&only),z,zz,1))return false;}}
 if(!ext)ext=make_unique<LO>(qid,did,adjH);
 LO::F e=ext->init(Wpos,Wneg),e2=ext->init(Vpos,Vneg);
 if(e.b<0||e2.b<0)return false;long long cross=ext->bil(e,e2);if((__int128)cross*cross>(__int128)e.b*e2.b)return false;
 sign[{i,int(&s-&f.site[i].V[0])}]={e,e2};return true;};

 vector<int>possible[12];int nsites=0;
 for(int i=0;i<12;i++){
 int a=dt[vcell[i]/6],b=dt[6+vcell[i]%6];if(a>b)swap(a,b);auto&dd=f.site[i];B req=one(a)|one(b);assert(a<66&&b<66&&a!=b);
 vector<int> exactRows;for(size_t page=0;page<dd.cols[a].size();page++){ll bits=dd.cols[a][page]&dd.cols[b][page];if(!bits)continue;
 for(B mask=alldark^req;mask&&bits;mask&=mask-1){int t=(ll)mask?__builtin_ctzll((ll)mask):64+__builtin_ctzll((ll)(mask>>64));assert(t<66);bits&=~dd.cols[t][page];}
 for(;bits;bits&=bits-1)exactRows.push_back(64*page+__builtin_ctzll(bits));}
 for(int c:exactRows){auto&s=dd.V[c];if((s.row&alldark)!=req)continue;B nb,nb2;if(valid(i,s,nb,nb2))possible[i].push_back(c);}
 activekeys+=!possible[i].empty();nsites+=!possible[i].empty();gross+=possible[i].size();}
 bool hit=false;int viable=0;for(int i=0;i<12;i++)if(!possible[i].empty())viable|=1<<i;
 if(__builtin_popcount(viable)>=3){
 auto pairOK=[&](int i,int j,int pi,int pj){auto&A=f.site[i].V[pi];auto&Bb=f.site[j].V[pj];int adj=f.r[i]==j;
 int h0=(A.x>>j&1)||adj,h1=(Bb.x>>i&1)||adj;
 if(A.x==Bb.x||A.t==Bb.t||(A.t==j&&!(Bb.x>>i&1))||(Bb.t==i&&!(A.x>>j&1)))return false;
 return pc(A.row&Bb.row)==1-adj&&pc(A.row&Bb.field)==3*(1-h1)&&pc(Bb.row&A.field)==3*(1-h0)&&pc(A.row&Bb.cut)==2*(1-h1)&&pc(Bb.row&A.cut)==2*(1-h0);};
 int linked[12]{};for(int i=0;i<12;i++)for(int j=0;j<i;j++){bool ok=false;for(int a:possible[i]){for(int b:possible[j])if(pairOK(i,j,a,b)){ok=true;break;}if(ok)break;}if(ok)linked[i]|=1<<j,linked[j]|=1<<i;}
 int chosen[3],val[3];
 function<bool(int,int)> dfsSite=[&](int d,int open){
 if(d==3){function<bool(int)> dfsVal=[&](int k){
 if(k==3){vector<LO::F*> fs;for(int j=0;j<3;j++){auto&z=sign.at({chosen[j],val[j]});fs.push_back(&z.first);fs.push_back(&z.second);}return ext->psd(fs);}int i=chosen[k];for(int a:possible[i]){
 bool ok=true;for(int v=0;v<k;v++)if(!pairOK(i,chosen[v],a,val[v])){ok=false;break;}if(!ok)continue;val[k]=a;if(dfsVal(k+1))return true;}return false;};return dfsVal(0);}
 while(__builtin_popcount(open)>=3-d){int x=__builtin_ctz(open);open^=1<<x;chosen[d]=x;if(dfsSite(d+1,open&linked[x]))return true;}return false;};
 hit=dfsSite(0,viable);if(hit)cout<<key<<" "<<um<<" "<<vm<<" "<<aa<<" "<<bb<<"\n";
 }
 wins+=hit;hist[nsites]++;if((count-skip)%5000==0)cerr<<"stage "<<count<<" one-sites "<<activekeys<<" eligible rows "<<gross<<" triple-panels "<<wins<<"\n";
 }
 cerr<<"total "<<count<<" triple boards "<<wins<<"\n";
}
