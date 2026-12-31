#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U z){return __builtin_popcountll(z);}int at(U z){return __builtin_ctzll(z);}U bit(int i){return U(1)<<i;}const U BM=2047ULL<<28,DM=127ULL<<21; 
U g[39],bad[39];int M[39][39],freq[128],id,par,hl[7],r[7],Z[39],LZ,SZ;long long calls,inh[20];int mode; 
int bal(int t,int k){if(!k)return t?99999:0;if(t<0)return bal(-t,k);int a=t/k,b=t%k;return a*a*(k-b)+(a+1)*(a+1)*b;}
bool local(U v){for(int i=0;i<39;i++)if(pc(g[i]&v)+int(v>>i&1)>2)return false;for(U w=v;w;w&=w-1)if(bad[at(w)]&v)return false;return true;}
vector<U> stars[4],trial;int x0,cap[39],fq[128];
vector<vector<U>> found;int cap0;bool solve(int j){calls++;int left=4-j;U mandatory=0,allowed=0;for(int a=0;a<39;a++){if(cap[a]<0||cap[a]>left)return false;if(cap[a])allowed|=bit(a);if(left&&cap[a]==left)mandatory|=bit(a);}if(j==4){found.push_back(trial);return found.size()>=cap0;}
 for(U v:stars[j]){if((v&mandatory)!=mandatory||(v&~allowed))continue;int z=(v>>21)&127;if(!fq[z])continue;bool ok=true;for(U w:trial)if(pc(w&v)>2){ok=false;break;}if(!ok)continue;for(U w=v;w;w&=w-1)cap[at(w)]--;fq[z]--;trial.push_back(v);
 ok=solve(j+1);
 for(U w=v;w;w&=w-1)cap[at(w)]++;fq[z]++;trial.pop_back();if(ok)return true;}return false;}
bool star(int x){x0=21+x;vector<int>near;for(int a=0;a<3;a++){U w=g[x0]&(30ULL<<(7*a));if(pc(w)==2)for(;w;w&=w-1)near.push_back(at(w));}assert(near.size()==4);U nm=0;for(int j:near)nm|=bit(j);for(auto &s:stars)s.clear();int ord[39]={};for(int i=0;i<4;i++)ord[near[i]]=i;
 U rm=0;for(int j=0;j<39;j++)if(M[x0][j]>0)rm|=bit(j);
 vector<U> bb[12];int bavail=rm>>28;for(int t=bavail;;t=(t-1)&bavail){bb[pc(t)].push_back(U(t)<<28);if(!t)break;}
 for(int a=0;a<7;a++)for(int b=7;b<14;b++)for(int c=14;c<21;c++){
 U w=bit(a)|bit(b)|bit(c);int ctr=(a==0)+(b==7)+(c==14);if(ctr>1||(w&~rm)||pc(w&nm)!=1)continue;int nh=(a>=1&&a<=4)+(b>=8&&b<=11)+(c>=15&&c<=18);
 for(int m=1;m<128;m++)if((m>>x&1)&&freq[m]){U z=w|(U(m)<<21);if(z&~rm)continue;int d=pc(m),zz=2+d-2*ctr-nh;
 for(U B:bb[1+ctr+d]){U v=z|B;if(!local(v))continue;int tots=0;for(U o=v;o;o&=o-1)tots+=Z[at(o)];int nz=-4*zz-2-tots,ln=14-pc(v);if(zz*zz+bal(nz,ln)+bal(SZ-zz-nz,59-ln)>LZ)continue;
 stars[ord[at(w&nm)]].push_back(v);}}}
 sort(stars,stars+4,[](const auto&a,const auto&b){return a.size()<b.size();});if(stars[0].empty())return false;copy(M[x0],M[x0]+39,cap);copy(freq,freq+128,fq);return solve(0);}
int main(int argc,char**argv){mode=argc>1;string tag;long long total=0;while(cin>>tag>>id>>par){assert(tag=="K");for(auto &z:g)cin>>z;int n;cin>>n;vector<int>p(n);for(auto &z:p)cin>>z;memset(freq,0,sizeof freq);int nv=60;for(auto m:p){freq[m]++;nv--;}for(int i=0;i<7;i++){int d=6-2*pc(g[i+21]&DM);for(int m:p)d-=int(m>>i&1);freq[1<<i]=d;nv-=d;}freq[0]=nv;
 bool ok=true;for(int i=0;i<39;i++){bad[i]=0;for(int j=0;j<39;j++){M[i][j]=(i==j?14:2-int(g[i]>>j&1))-pc(g[i]&g[j]);assert(M[i][j]>=0);if(i!=j&&!M[i][j])bad[i]|=bit(j);}}
 U allnear=30|(30ULL<<7)|(30ULL<<14);for(int i=0;i<7;i++){r[i]=pc(g[21+i]&allnear);hl[i]=0;for(int a=0;a<3;a++)hl[i]+=pc(g[21+i]&(30ULL<<(7*a)))==2;}
 SZ=-11;LZ=37;for(int i=0;i<39;i++){Z[i]=i<21?(i%7>=5?-1:0):(i<28?3+pc(g[i]&DM)-r[i-21]:pc(g[i]&DM)-2);SZ-=Z[i];LZ-=Z[i]*Z[i];}
 if(LZ<bal(SZ,60)){inh[0]++;continue;}
 for(int i=0;i<39&&ok;i++){int sm=-4*Z[i]-2;for(U v=g[i];v;v&=v-1)sm-=Z[at(v)];int n=M[i][i];if(bal(sm,n)+bal(SZ-sm,60-n)>LZ)ok=false;}if(!ok){inh[1]++;continue;}
 vector<vector<U>> best;int mark=-1;for(int i=0;i<4;i++)if(hl[i]==2){found.clear();cap0=mark<0?1000000:best.size();star(i);if(mark<0||found.size()<best.size()){assert(found.size()<1000000);best=found;mark=i;}if(best.empty())break;}if(best.empty())inh[5]++;else{inh[7]+=best.size();if(mode)for(const auto &v:best){cout<<"K "<<id<<' '<<par;cout<<' '<<mark;for(int i=0;i<39;i++){U k=g[i];for(int j=0;j<4;j++)if(v[j]>>i&1)k|=bit(39+j);cout<<' '<<k;}for(auto k:v)cout<<' '<<k;cout<<' '<<p.size();for(int z:p)cout<<' '<<z;cout<<'\n';}}
 total++;if(!(total%10000))cerr<<"step "<<total<<" open "<<inh[7]<<'\n';}cerr<<"END ";for(int i=0;i<8;i++)cerr<<inh[i]<<' ';cerr<<calls<<'\n';}
