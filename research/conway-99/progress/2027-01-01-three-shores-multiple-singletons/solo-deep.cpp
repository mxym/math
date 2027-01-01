#define main original_main
#include "solodirect.cpp"
#undef main
// Every genuine completion must realize some column bearing any specified open pair.
// If all k columns carrying a demanded pair of multiplicity k are needed, any one may be named first.
long long calls,budget=1000,terminal;int depthmax=43,maxcells=0;vector<int> tags;int layers[60];
bool go(const vector<U>* oldpool=nullptr){
 if(++calls>budget)return true;++layers[n];ext=99-n;init(tags);
 if(!setup()||!celle(2))return false;borq[0].prep(false);borq[1].prep(true);
 vector<U> pool;if(!oldpool){for(int t=0;t<128;t++)if(freq[t])for(auto row:raregen(t))pool.push_back(row.v);}else{
 for(U vv:*oldpool){int tag=(vv>>21)&127;if(!freq[tag])continue;int z=2+pc(tag)-pc(vv&nearM)-2*pc(vv&cm);
 for(U hi:{U(0),bit(n-1)}){U v=vv|hi;if(local(v)&&vbound(v,z)&&borq[0].good(v)&&borq[1].good(v))pool.push_back(v);}}
 }
 const int h=pool.size(),N=n*n+343+128;vector<int> cnt(N),target(N,-2),paid(N);vector<int8_t> state(h,-1);
 vector<vector<int>> ix(N),by(h);auto add=[&](int b,int r){cnt[r]++;ix[r].push_back(b);by[b].push_back(r);};
 for(int i=0;i<n;i++)for(int j=i;j<n;j++)target[i*n+j]=M[i][j];
 for(int l=0;l<128;l++)target[n*n+343+l]=freq[l];
 for(int k=0;k<h;k++){U v=pool[k];for(U s=v;s;s&=s-1)for(U t=s;t;t&=t-1)add(k,at(s)*n+at(t));
 int l=n*n+at(v&127)*49+at((v>>7)&127)*7+at((v>>14)&127);target[l]=-1;add(k,l);add(k,n*n+343+((v>>21)&127));}
 for(;;){bool change=false;for(int r=0;r<N;r++){int t=target[r];if(t< -1)continue;
 if(paid[r]>(t==-1?1:t)||(t>=0&&cnt[r]+paid[r]<t))return false;
 if(!cnt[r])continue;int z=paid[r]==(t==-1?1:t)?0:(t>=0&&paid[r]+cnt[r]==t?1:-1);if(z<0)continue;
 for(auto k:ix[r])if(state[k]<0){state[k]=z;change=true;for(int q:by[k]){cnt[q]--;paid[q]+=z;}}
 }if(!change)break;}
 if(n==depthmax){terminal++;return true;}
 vector<int> options;for(int k=0;k<h;k++)if(state[k]==1){options={k};break;}
 if(options.empty()){int best=-1,key=INT_MAX;for(int i=0;i<n;i++)for(int j=i;j<n;j++)if(M[i][j]>0&&cnt[i*n+j]<key){best=i*n+j;key=cnt[best];}
 if(best<0||!key)abort();for(int k:ix[best])if(state[k]<0)options.push_back(k);}
 maxcells=max(maxcells,(int)options.size());
 vector<U> live;for(int a=0;a<h;a++)if(state[a]!=0)live.push_back(pool[a]);
 for(int k:options){const int N=n;U v=pool[k];g[N]=v;for(U t=v;t;t&=t-1)g[at(t)]|=bit(N);n=N+1;
 bool ok=go(&live);n=N;for(U t=v;t;t&=t-1)g[at(t)]^=bit(N);
 if(ok)return true;}
 return false;
}
int main(int ac,char**av){if(ac>1)budget=stoll(av[1]);if(ac>2)depthmax=stoi(av[2]);assert(depthmax<=53);
 string line;while(getline(cin,line)){istringstream in(line);string head;int id,bno;in>>head>>id>>bno>>n;assert(head=="BOARD"&&n==40);
 for(int i=0;i<n;i++)in>>g[i];tags={(int)((g[39]>>21)&127)};assert(pc(tags[0])>=2);calls=terminal=maxcells=0;fill(layers,layers+60,0);
 bool keep=go();cout<<id<<" "<<bno<<" "<<keep<<" "<<calls<<" "<<terminal<<" "<<maxcells;for(int i=40;i<=depthmax;i++)cout<<" "<<layers[i];cout<<"\n"<<flush;}
 return 0;
}
