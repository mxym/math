#include "common.hpp"
// Anchors given by distinct actual exterior masks; recover an induced 18+k vertex board (e=0).
Dat multicap(Dat& X,SU&H,const vector<int>&K,int ag){assert(Esize==0&&H.off==0&&K.size()<=8);int n=K.size(),N=18+n;U A[28]{};vector<int>left=H.h;for(int i=0;i<18;i++)A[i]=a[i];set<int>multi;for(int u=0;u<n;u++){int k=K[u];assert(left.at(k)>0);left[k]--;A[18+u]=H.V[k];for(int t=0;t<18;t++)if(A[18+u]&B(t))A[t]|=B(18+u);for(int v=0;v<u;v++)if(ag&(1<<(u*(u-1)/2+v))){A[18+u]|=B(18+v);A[18+v]|=B(18+u);}}
 for(int i=0;i<N;i++)for(int j=0;j<i;j++)if(cnt(A[i]&A[j])+bool(A[i]&B(j))>2)throw 3;
 for(int u=0;u<n;u++)for(int v=0;v<u;v++)if((A[18+u]&B(18+v))&&((H.iso[K[u]]&H.mask[K[v]])||(H.iso[K[v]]&H.mask[K[u]])))throw 3;
 vector<SU::F>rhs;for(int u=0;u<n;u++){auto r=H.hi[K[u]];for(int v=0;v<n;v++)if(A[18+u]&B(18+v))for(int f=0;f<25;f++)r[f]-=H.features[K[v]][f];for(int f=0;f<25;f++)if(r[f]<0||r[f]>r[0]*H.fmax[f])throw 3;rhs.push_back(r);}
 Dat Y;Y.b=X.b;Y.eq=X.eq;for(int k:K)for(auto [r,v]:X.cols[k])Y.b[r]-=v;for(int u=0;u<H.roles.size();u++)if(Y.b[u]<0)throw 3;
 int rs=Y.b.size();for(auto ar:rhs)for(int y:ar)Y.row(y);int pids[28][28],tri[28][28][28];for(int u=18;u<N;u++)for(int v=18;v<u;v++)pids[u][v]=Y.row(2-bool(A[u]&B(v))-cnt(A[u]&A[v]));
 for(int u=18;u<N;u++)for(int v=0;v<u;v++)for(int w=0;w<v;w++){int k=1-cnt(A[u]&A[v]&A[w]);if(k<0)throw 3;tri[u][v][w]=Y.row(k,0);}
 vector<int>lo(K.size()),mt(H.roles.size());for(int k:K)mt[H.rid[k]]++;
 vector<vector<int>> Z(left.size());for(int k=0;k<left.size();k++){if(!left[k]||mt[H.rid[k]]==H.caps[H.rid[k]])continue;U V=H.V[k];for(int z=0;z<(1<<n);z++){U ng=V|(z<<18);bool ok=1;for(int t=0;t<N&&ok;t++)if(cnt(ng&A[t])+bool(ng&B(t))>2)ok=0;if(!ok)continue;auto my=H.hi[k];for(int u=0;u<n;u++)if(z&B(u)){if((H.iso[K[u]]&H.mask[k])||(H.iso[k]&H.mask[K[u]])){ok=0;break;}for(int f=0;f<25;f++){
  if(H.features[k][f]>rhs[u][f]||H.fmax[f]-H.features[k][f]>rhs[u][0]*H.fmax[f]-rhs[u][f]){ok=0;break;}my[f]-=H.features[K[u]][f];}}
  for(int f=0;f<25;f++)if(my[f]<0||my[f]>my[0]*H.fmax[f])ok=0;if(ok)Z[k].push_back(z);
 }}
 for(int k=0;k<left.size();k++){if(Z[k].empty())continue;int br=Z[k].size()>1?Y.row(left[k],0):-1;for(int z:Z[k]){U ng=H.V[k]|(z<<18);auto col=X.cols[k];if(br>=0)col.push_back({br,1});for(int u=0;u<n;u++)if(z&B(u)){for(int f=0;f<25;f++)if(H.features[k][f])col.push_back({rs+25*u+f,H.features[k][f]});for(int v=0;v<u;v++)if(z&B(v))col.push_back({pids[18+u][18+v],1});U q=ng&(B(18+u)-1);while(q){int v=pop(q);U lo=ng&(B(v)-1);while(lo)col.push_back({tri[18+u][v][pop(lo)],1});}}
 Y.cols.push_back(move(col));Y.h.push_back(left[k]);Y.tag.push_back({k,z,0});}}
 // For an upper-bound or equality row with all coefficients nonnegative and RHS zero, remove all columns hitting it.
 vector<int>negrow(Y.b.size(),0);for(auto&w:Y.cols)for(auto[r,v]:w)if(v<0)negrow[r]=1;for(int k=0;k<Y.cols.size();k++)for(auto[r,v]:Y.cols[k])if(!negrow[r]&&v>0&&Y.b[r]==0){Y.h[k]=0;break;}
 return Y;
}
using LL=long long;using Row=vector<pair<int,int>>;
LL nrBoard=0,nrPrice=0,nrEmpty=0,nrDiag=0,maxdepth=0,minGap=LLONG_MAX,nColumns=0,nCoeff=0,branches=0;
Row rdY(istream&i){int n;i>>n;assert(i&&n>=0);Row w(n);for(auto &e:w)i>>e.first>>e.second;assert(i);return w;}
LL testY(const Dat&M,Row w){vector<LL>y(M.b.size());LL lhs=0,rhs=0;for(auto[r,v]:w){assert(r>=0&&r<M.b.size()&&v&&!y[r]&&(M.eq[r]||v<0));y[r]=v;lhs+=y[r]*M.b[r];}for(int j=0;j<M.cols.size();j++){LL a=0;for(auto [r,v]:M.cols[j])a+=y[r]*v;rhs+=M.h[j]*max(0LL,a);}nCoeff+=w.size();assert(lhs>rhs);return lhs-rhs;}
struct TProof{int mode=0,sign=0,r=0;vector<pair<int,int>>J;Row y;};
using Key=pair<vector<int>,int>;using Tree=map<Key,TProof>;

int ntail=0;
void show20(SU&H,const vector<int>&K,int ag){assert(K.size()==6&&ag==10635);int n=24;U A[24]{};copy(a,a+18,A);
for(int i=0;i<6;i++){A[18+i]=H.V.at(K[i]);for(int t=0;t<18;t++)if(A[18+i]&B(t))A[t]|=B(18+i);for(int j=0;j<i;j++)if(ag&B(i*(i-1)/2+j)){A[18+i]|=B(18+j);A[18+j]|=B(18+i);}}
U S=(B(14)-1)|((B(6)-1)<<18),O=B(10)-1,Hh=S^O,Uplus=0,Upend=B(0),seen=B(0);int col[24]{};col[0]=1;
while(Upend){int t=pop(Upend);for(U ne=A[t]&S;ne;){int y=pop(ne);if(col[y])assert(col[y]==-col[t]);else{col[y]=-col[t];seen|=B(y);Upend|=B(y);}}}assert(seen==S);
for(int t=0;t<24;t++)if(col[t]>0)Uplus|=B(t);assert(cnt(Uplus&Hh)==5&&cnt(Uplus&O)==5);
int w[24]{},w2=0;for(int t=0;t<24;t++)if(S&B(t)){w[t]=col[t]*(1+bool(Hh&B(t)));w2+=w[t]*w[t];if(t<10)assert(cnt(A[t]&Hh)==2&&!(A[t]&O));else assert(cnt(A[t]&Hh)==3&&cnt(A[t]&O)==2);}
assert(w2==50);for(int t=0;t<24;t++){int n=0;for(U ne=A[t]&S;ne;)n+=w[pop(ne)];assert(n==-4*w[t]);}
for(int i=0;i<24;i++)if(Hh&B(i))for(int j=0;j<i;j++)if((Hh&B(j))&&col[i]==col[j])assert(cnt(A[i]&A[j]&S)==2);
ntail++;cout<<"CORE";for(int k:K)cout<<" "<<k;cout<<"; bipartite saturating support norm=50"<<endl;
}
// At a certified six-anchor terminal, couple the 75 outside sites by actual undirected edges.
void endedge(const Dat&M,SU&H,const vector<int>&K,int ag,const Row&price){
 assert(K.size()==6&&ag==10635);const array<int,10> big={10,11,12,13,18,19,20,21,22,23};
 U A[24]{};copy(a,a+18,A);for(int i=0;i<6;i++){A[18+i]=H.V.at(K[i]);for(int t=0;t<18;t++)if(A[18+i]&B(t))A[t]|=B(18+i);for(int j=0;j<i;j++)if(ag&B(i*(i-1)/2+j)){A[18+i]|=B(18+j);A[18+j]|=B(18+i);}}
 U lo=B(10)-1,hi=0;for(int i:big)hi|=B(i);U S=lo|hi;int w[24]{};w[0]=1;U todo=1,seen=1;while(todo){int t=pop(todo);for(U m=A[t]&S;m;){int k=pop(m),v=(w[t]>0?-1:1)*(1+bool(hi&B(k)));if(w[k])assert(w[k]==v);else{w[k]=v;todo|=B(k);seen|=B(k);}}}assert(seen==S);auto dotw=[&](U mask){int s=0;while(mask)s+=w[pop(mask)];return s;};for(int i=0;i<24;i++)assert(dotw(A[i])==-4*w[i]);
 U hp=0,hm=0;for(int i:big)(w[i]>0?hp:hm)|=B(i);assert(cnt(hp)==5&&cnt(hm)==5);for(U y:{hp,hm})for(int i:big)for(int j:big)if(i<j&&(y&B(i))&&(y&B(j)))assert(cnt(A[i]&A[j]&S)==2);
 using Sig=array<int,15>;Dat D;D.b=M.b;D.eq=M.eq;vector<int>cap(1024,-1);
 for(int i=0;i<10;i++)for(int j=0;j<i;j++)if(w[big[i]]*w[big[j]]<0){int s=B(i)|B(j);cap[s]=2-bool(A[big[i]]&B(big[j]))-cnt(A[big[i]]&A[big[j]]);assert(cap[s]>=0);}
 for(int i=0;i<10;i++){int u=14-cnt(A[big[i]]);for(int j=0;j<10;j++)if(j!=i&&cap[B(i)|B(j)]>=0)u-=cap[B(i)|B(j)];assert(u>=0);cap[B(i)]=u;}
 int n0=75;for(int i=1;i<1024;i++)if(cap[i]>=0)n0-=cap[i];assert(n0>=0);cap[0]=n0;
 vector<Sig> tag,rem;map<Sig,int> ids;for(int i=0;i<(int)M.h.size();i++)if(M.h[i]){auto[k,z,zz]=M.tag[i];U v=H.V[k]|(U(z)<<18);if(dotw(v)||cnt(v&hp)>1||cnt(v&hm)>1)continue;Sig sig{},q{};sig[0]=1;q[0]=14-cnt(v);for(int j=0;j<10;j++){int t=big[j];sig[1+j]=bool(v&B(t));q[1+j]=2-sig[1+j]-cnt(v&A[t]);}
 for(int j=0;j<4;j++){sig[11+j]=bool(H.mask[k]&B(j));q[11+j]=H.hi[k][3+j];for(int r=0;r<6;r++)if(z&B(r))q[11+j]-=H.features[K[r]][3+j];}
 for(int z:q)assert(z>=0);tag.push_back(sig);rem.push_back(q);ids[sig]=0;D.h.push_back(M.h[i]);D.cols.push_back(M.cols[i]);}
 int n=0;vector<Sig> groups;vector<int>gs;for(auto&[sig,ind]:ids){ind=n++;groups.push_back(sig);int u=0;for(int t=0;t<10;t++)u+=sig[1+t]*B(t);assert(cap[u]>=0);gs.push_back(u);}
 int off=D.b.size();for(int i=0;i<15*n;i++)D.row(0);vector<int>cb(n);for(int i=0;i<tag.size();i++){int c=ids.at(tag[i]);cb[c]+=D.h[i];for(int r=0;r<15;r++)if(rem[i][r])D.cols[i].push_back({off+c*15+r,-rem[i][r]});}
 for(int c=0;c<n;c++)cb[c]=min(cb[c],cap[gs[c]]);
 for(int c=0;c<n;c++)for(int d=c;d<n;d++){int h=c==d?cb[c]*(cb[c]-1)/2:cb[c]*cb[d];if(c!=d&&gs[c]==gs[d])h=min(h,cap[gs[c]]*(cap[gs[c]]-1)/2);if(!h||cnt(gs[c]&gs[d])>1)continue;vector<pair<int,int>> col;
 for(int r=0;r<15;r++){if(groups[d][r])col.push_back({off+c*15+r,groups[d][r]});if(groups[c][r])col.push_back({off+d*15+r,groups[c][r]});}D.h.push_back(h);D.cols.push_back(move(col));}
 auto gap=testY(D,price);minGap=min(minGap,gap);cout<<"EDGE "<<n<<" groups, "<<D.b.size()<<" rows, "<<D.h.size()<<" columns, "<<price.size()<<" prices, exact gap "<<gap<<endl;
}

bool evalM(Dat&X,SU&H,const Tree&pro,const vector<int>&K,int a){auto it=pro.find({K,a});if(it==pro.end())return 0;auto &p=it->second;nrBoard++;maxdepth=max(maxdepth,(LL)K.size());
 Dat M;try{M=multicap(X,H,K,a);}catch(int c){assert(p.mode==1);nrEmpty++;return 1;}assert(p.mode!=1);
 nColumns+=M.h.size();if(p.mode==3){show20(H,K,a);endedge(M,H,K,a,p.y);return 1;}if(p.mode==0){minGap=min(minGap,testY(M,p.y));nrPrice++;return 1;}assert(p.mode==2&&K.size()<8&&p.r>=0&&p.r<M.b.size()&&(p.sign==-1||p.sign==1)&&(M.eq[p.r]||p.sign<0));
 set<pair<int,int>> accept(p.J.begin(),p.J.end()),seen;assert(accept.size()==p.J.size());LL outside=0;for(int j=0;j<M.cols.size();j++)if(M.h[j]){LL v=0;for(auto[r,z]:M.cols[j])if(r==p.r)v+=z*p.sign;auto [k,z,unused]=M.tag[j];if(accept.count({k,z}))seen.insert({k,z});else outside+=M.h[j]*max(0LL,v);}assert(seen==accept&&((LL)p.sign)*M.b[p.r]>outside);branches++;
 bool ok=1;for(auto[k,z]:p.J){auto L=K;L.push_back(k);ok&=evalM(X,H,pro,L,a+(z<<(K.size()*(K.size()-1)/2)));}return ok;}
int main(int ac,char**av){assert(ac==2||ac==3);bool dry=ac==3;ifstream f(av[1]);for(int i=0;i<10;i++)cin>>c[i]>>m[i];for(int g=0;g<4;g++){cin>>ic[g];for(auto&v:o[g])cin>>v;}for(auto&v:ff)cin>>v;cin>>Esize;assert(cin&&Esize==0);init();assert(cnt(pos)==5);auto X=make();SU H(X);int np;f>>np;for(int j=0;j<np;j++){int k,code;f>>k>>code;Row y=rdY(f);H.eliminate(k,code,y);}SU Hb(X);Hb.h=H.h;int nb;f>>nb;for(int j=0;j<nb;j++){int k;f>>k;auto y=rdY(f);Hb.eliminate(k,4,y);}
 int r,x;f>>r>>x;assert(r>=0&&r<X.b.size()&&X.b[r]>0&&X.eq[r]);set<int>posu;for(int k=0;k<X.h.size();k++)if(Hb.h[k]){int w=0;for(auto [q,v]:X.cols[k])if(q==r)w+=v;if(w>0)posu.insert(k);}assert(posu==set<int>{x}&&H.h[x]==1&&H.mask[x]==5&&H.V[x]==68);assert(c[2]==1&&c[6]==3&&cnt(pos&68)==2);
 vector<int>d[3];assert(H.hi[x][1]==1&&H.hi[x][7+11]==1&&H.hi[x][7+13]==1);for(int k=0;k<H.h.size();k++)if(k!=x&&H.h[k]>0&&cnt(H.V[k]&H.V[x])<=1&&!(H.mask[k]&H.iso[x])&&!(H.iso[k]&H.mask[x])&&H.consume(k,H.features[x])&&H.consume(x,H.features[k])){auto v=H.features[k];if(v[1]){assert(X.tag[k][1]==-1&&H.mask[k]==10);d[0].push_back(k);}if(v[18]){assert(X.tag[k][1]==1&&H.mask[k]==2);d[1].push_back(k);}if(v[20]){assert(X.tag[k][1]==3&&H.mask[k]==8);d[2].push_back(k);}}
 int npf;f>>npf;Tree tab;for(int u=0;u<npf;u++){int n,a,mode;f>>n>>a>>mode;assert(n>=2&&n<=8);vector<int>K(n);for(auto&k:K)f>>k;TProof pr;pr.mode=mode;if(mode==0||mode==3)pr.y=rdY(f);if(mode==2){f>>pr.r>>pr.sign;pr.J=rdY(f);}assert(f);assert(tab.emplace(Key{K,a},pr).second);}
 bool ok=true;int missing=0;for(int y:d[0]){if(evalM(X,H,tab,{x,y},1))continue;for(int u:d[1]){assert((H.iso[y]&H.mask[u])||(H.mask[y]&H.iso[u]));if(evalM(X,H,tab,{x,y,u},3))continue;for(int v:d[2]){assert((H.iso[y]&H.mask[v])||(H.mask[y]&H.iso[v]));for(int uv:{0,1}){if(!evalM(X,H,tab,{x,y,u,v},11+32*uv)){ok=0;missing++;}}}}}
 assert(ok&&ntail==2);string tail;assert(!(f>>tail)&&!(cin>>tail));cout<<"COVER "<<d[0].size()<<"/"<<d[1].size()<<"/"<<d[2].size()<<" "<<nrBoard<<" "<<nrEmpty<<" "<<nrPrice<<" "<<branches<<" "<<maxdepth<<" cols="<<nColumns<<" coeff="<<nCoeff<<" gap="<<minGap<<" uncertified="<<missing<<endl;}
