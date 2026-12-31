#include <bits/stdc++.h>
using namespace std; using u32=unsigned; int pc(int x){return __builtin_popcount((unsigned)x);} int bi(int x){return __builtin_ctz((unsigned)x);}
struct Top{int id;array<int,12>A,tk,pn;};map<array<int,12>,vector<Top>> tops;
int K[14],fp[12],al[12],tk[12],pn[12],qty[12][6],ne[12][6];int vr[12],use,as[12];Top t;
long long calls=0;int found=0; int cc[12][12],ca[12][14];int goal=1;
int legal(int pos,int r){
 if(t.tk[pos]!=tk[r]||t.pn[pos]!=pn[r])return 0;
 int z=t.A[pos];int adj=0;for(int k=0;k<12;k++)if(as[k]!=-1){int v=as[k];if((t.A[pos]>>k&1)&&!(al[r]>>v&1))return 0;
 if(cc[r][v]+pc(t.A[pos]&t.A[k])+(t.A[pos]>>k&1)>2)return 0;if(z>>k&1)adj|=1<<v;}
 int n14[14]={},rem[6];copy(qty[r],qty[r]+6,rem);
 for(int v=adj;v;v&=v-1){int i=bi(v);for(int h=0;h<6;h++){rem[h]-=ne[i][h];if(rem[h]<0)return 0;}for(int w=fp[i];w;w&=w-1)if(++n14[bi(w)]>ca[r][bi(w)])return 0;}
 // Existing assigned neighbors must also still have space for this vertex.
 for(int w=z;w;w&=w-1){int k=bi(w),i=as[k];if(i<0)continue;
  for(int b=fp[r];b;b&=b-1){int h=bi(b);int n=1;for(int a=t.A[k];a;a&=a-1){int f=as[bi(a)];if(f>=0)n+=fp[f]>>h&1;}if(n>ca[i][h])return 0;}
  for(int h=0;h<6;h++)if(ne[r][h]){int n=ne[r][h];for(int a=t.A[k];a;a&=a-1){int f=as[bi(a)];if(f>=0)n+=ne[f][h];}if(n>qty[i][h])return 0;}
 }
 return 1;
}
void search(int left){ ++calls;if(!left){++found;return;}int best=0,nn=13,p=-1;
 for(int w=left;w;w&=w-1){int k=bi(w),ok=0;for(int a=4095^use;a;a&=a-1){int r=bi(a);if(legal(k,r))ok|=1<<r;}int n=pc(ok);if(!n)return;if(n<nn){best=ok;nn=n;p=k;if(n==1)break;}}
 for(int a=best;a;a&=a-1){int r=bi(a);as[p]=r;use^=1<<r;search(left^(1<<p));use^=1<<r;as[p]=-1;if(found>=goal)return;}
}
int main(int argc,char**argv){ifstream fi(argv[1]);int id,e,j,b,s;while(fi>>id>>e>>j>>b>>s){Top x;x.id=id;for(auto&v:x.A)fi>>v;
 for(int m=0;m<4096;m++)if(pc(m)==6){array<int,12>key;
  for(int i=0;i<12;i++){x.tk[i]=(m>>i&1)*2-1;x.pn[i]=2*pc(x.A[i]&m)-pc(x.A[i]);key[i]=x.tk[i]*16+x.pn[i];}sort(key.begin(),key.end());tops[key].push_back(x);}
 }
 int g,y; map<int,int>first;int last=-1,it=0,n=0,pass=0;
 while(cin>>g>>y){for(auto&v:K)cin>>v;for(auto&v:fp)cin>>v;for(auto&v:al)cin>>v;for(int i=0;i<12;i++)cin>>tk[i]>>pn[i];for(auto&r:qty)for(auto&v:r)cin>>v;for(auto&r:ne)for(auto&v:r)cin>>v;
  if(first.count(g))continue;array<int,12>key;for(int i=0;i<12;i++){key[i]=tk[i]*16+pn[i];for(int k=0;k<12;k++)cc[i][k]=pc(fp[i]&fp[k]);for(int a=0;a<14;a++)ca[i][a]=2-(fp[i]>>a&1)-pc(fp[i]&K[a]);}
  sort(key.begin(),key.end());found=0;for(auto&x:tops[key]){t=x;fill(as,as+12,-1);use=0;search(4095);if(found){first[g]=t.id;pass++;break;}}
  cout<<g<<" "<<y<<" "<<found<<" "<<(found?t.id:-1)<<" "<<calls<<"\n"; if(g!=last){cerr<<"row "<<g<<" "<<y<<" "<<found<<" "<<calls<<"\n";last=g;}it++;}
 cerr<<"end "<<it<<" "<<pass<<" "<<calls<<"\n";
}
