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
#include "erankS.inc"
#include "transfer.inc"
#include "angle20.inc"
#include "fknown.inc"
#include "row.inc"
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
 if(argc>3 && atoi(argv[3]))for(int k=0;k<12;k++){swap(lm[k],rm[k]);swap(uc[k],vc[k]);}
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
 unique_ptr<Ext> ext;
 auto valid=[&](int i,const R&s,B &Wneg,B&Vneg){
 B Wpos=one(98)|one(qid[i]),Vpos=one(13)|one(i);Wneg=(near & ~(one(13)|B(s.x)))|(s.field<<14);
 B qnbr=(s.row<<14)|one(13)|one(i);
 B roots=Wpos|Vpos,neighbors[4]={adjH[98],adjH[13],adjH[i],qnbr};B seen=0,twice=0,three=0;
 for(B m:neighbors){three|=twice&m;twice|=seen&m;seen|=m;}
 if(three&~roots)return false;B once=seen&~twice&~roots;twice&=~roots;
 if((twice&~Wneg)||(Wneg&~(once|twice)))return false;
 Vneg=twice|(once&~Wneg);assert(pc(Wneg)==24&&pc(Vneg)==24);
 Tvec tv[2];if(!transfers(oriented,adjH,namedList,Wpos,Wneg,qnbr,qid[i],tv))return false;
 int h0=(oriented[0][1]&one(qid[i]))?0:1,h1=(oriented[2][1]&one(qid[i]))?2:3;Money bill;
 if(!marked(oriented[h0],oriented[h1],adjH,i,qid,qnbr,Wneg,Vneg,bill))return false;
 for(int k=0;k<nt;k++){int h=namedList[k];B a=(h==qid[i]?qnbr:adjH[h]);B m=one(h);
 for(int t=0;t<2;t++){B neg=t?Vneg:Wneg,pos=t?Vpos:Wpos;int r=!!(pos&m)-!!(neg&m);
 int actualTarget=4*r+4+pc(a&pos),seen=pc(a&neg);
 if(seen>actualTarget || seen+14-pc(a)<actualTarget)return false;}}
 for(int k=0;k<4;k++){B P=oriented[k][0],N=oriented[k][1];
 for(int t=0;t<2;t++){B wn=t?Vneg:Wneg,wp=t?Vpos:Wpos;
 B only=~(wn|wp),yo=~(P|N);B z=wp&N,zz=wn&P;
 if(!check((wp&yo)|(N&only),(wn&yo)|(P&only),z,zz,1))return false;}}
 if(!ext)ext=make_unique<Ext>(qid,did,adjH);return ext->good(i,qnbr,Wpos,Wneg,Vpos,Vneg);};

 vector<int>possible[12];int nsites=0;
 for(int i=0;i<12;i++){
 int a=dt[vcell[i]/6],b=dt[6+vcell[i]%6];if(a>b)swap(a,b);auto&dd=f.site[i];B req=one(a)|one(b);assert(a<66&&b<66&&a!=b);
 vector<int> exactRows;for(size_t page=0;page<dd.cols[a].size();page++){ll bits=dd.cols[a][page]&dd.cols[b][page];if(!bits)continue;
 for(B mask=alldark^req;mask&&bits;mask&=mask-1){int t=(ll)mask?__builtin_ctzll((ll)mask):64+__builtin_ctzll((ll)(mask>>64));assert(t<66);bits&=~dd.cols[t][page];}
 for(;bits;bits&=bits-1)exactRows.push_back(64*page+__builtin_ctzll(bits));}
 for(int c:exactRows){auto&s=dd.V[c];if((s.row&alldark)!=req)continue;B nb,nb2;if(valid(i,s,nb,nb2))possible[i].push_back(c);}
 activekeys+=!possible[i].empty();nsites+=!possible[i].empty();gross+=possible[i].size();}
 bool hit=false;
 for(int i=0;i<12&&!hit;i++)for(int j=i+1;j<12&&!hit;j++)for(int pi:possible[i]){auto&A=f.site[i].V[pi];int adj=f.r[i]==j;int h0=((A.x>>j&1)||adj);
 for(int pj:possible[j]){auto&Bb=f.site[j].V[pj];int h1=((Bb.x>>i&1)||adj);
 if(A.x==Bb.x||A.t==Bb.t||(A.t==j&&!(Bb.x>>i&1))||(Bb.t==i&&!(A.x>>j&1)))continue;
 if(pc(A.row&Bb.row)!=1-adj||pc(A.row&Bb.field)!=3*(1-h1)||pc(Bb.row&A.field)!=3*(1-h0)||pc(A.row&Bb.cut)!=2*(1-h1)||pc(Bb.row&A.cut)!=2*(1-h0))continue;
 B ns[4],ps[4]={one(98)|one(qid[i]),one(13)|one(i),one(98)|one(qid[j]),one(13)|one(j)};
 auto negset=[&](int k,const R&s,B&wn,B&vn){B roots=one(98)|one(13)|one(k)|one(qid[k]);B seen=0,tw=0;for(B m:{adjH[98],adjH[13],adjH[k],(s.row<<14)|one(13)|one(k)}){tw|=seen&m;seen|=m;}wn=(near & ~(one(13)|B(s.x)))|(s.field<<14);vn=((tw|((seen&~tw)&~wn))&~roots);};
 negset(i,A,ns[0],ns[1]);negset(j,Bb,ns[2],ns[3]);bool good=true;
 for(int t=0;t<2;t++)for(int h=2;h<4;h++){B p=ps[t],n=ns[t],pp=ps[h],nn=ns[h],c=~(p|n),d=~(pp|nn);if(!check((p&d)|(nn&c),(n&d)|(pp&c),p&nn,n&pp,0))good=false;}
 if(!good)continue;B qr[2]={A.row<<14,Bb.row<<14};if(!ext->joint(i,j,ns,ps,qr))continue;
 B rfull[2]={qr[0]|one(13)|one(i),qr[1]|one(13)|one(j)};
 Force ff;if(!ff.run(named,adjH,oriented,qid[i],qid[j],rfull,ps,ns))continue;
 bool local=true;vector<pair<int,int>> order;
 for(int y=0;y<99;y++){int n=pc(ff.may[y]&~ff.yes[y]);if(n)order.push_back({n,y});}sort(order.begin(),order.end());
 for(auto [n,y]:order){Rowtest row(ff,y,ps,ns,oriented);if(!row.run()){local=false;break;}}
 if(!local)continue;
 for(int round=0;round<5;round++){int tot=0;for(int h=0;h<99;h++)tot+=pc(ff.may[h]&~ff.yes[h]);
  if(!ext->colsforce(ff)||!ff.run(named,adjH,oriented,qid[i],qid[j],rfull,ps,ns,true)){local=false;break;}
  int after=0;for(int h=0;h<99;h++)after+=pc(ff.may[h]&~ff.yes[h]);if(after==tot)break;
 }
 if(!local)continue;goodpairs++;
 cout<<"board "<<count<<" "<<key<<" "<<um<<" "<<vm<<" "<<aa<<" "<<bb<<" "<<i<<" "<<j<<" "<<pi<<" "<<pj<<"\n";
 auto wr=[&](B v){cout<<ll(v>>64)<<" "<<ll(v)<<" ";};
 for(int h=0;h<99;h++){wr(ff.yes[h]);wr(ff.may[h]);cout<<"\n";}
 for(int k=0;k<4;k++){wr(ps[k]);wr(ns[k]);wr(oriented[k][0]);wr(oriented[k][1]);cout<<"\n";}
 cout.flush();
 }if(hit)break;}
 wins+=hit;hist[nsites]++;if((count-skip)%250==0)cerr<<"stage "<<count<<" one-sites "<<activekeys<<" eligible rows "<<gross<<" pair-panels "<<wins<<"\n";
 }
 cout<<"sample rows "<<gross<<" keys "<<activekeys<<" with pair "<<wins<<" across "<<min((long long)stop,count-skip)<<"\n";for(auto [k,n]:hist)cout<<k<<":"<<n<<" ";cout<<"\n";
}
