#include<bits/stdc++.h>
using namespace std; constexpr int L=2048;using B=bitset<L>;
B N[L];int tp[L],x[L][4],n,threshold,maxadd;long long steps[16];vector<int> work;int best;
long long fin=0,cancel=0;
map<tuple<int,int,int,int,int,int,int>,long long> hist;
void emit(){
 int n=3+work.size(),A[16]{},X[16][4]{{2,4,4,0},{4,2,4,0},{4,4,2,0}};
 // Each triple is root 0 and two exclusive nonmate wings (2,3), (4,5), (6,7)
 A[0]=13;A[1]=49;A[2]=193;
 for(int i=3;i<n;i++){A[i]=tp[work[i-3]];copy(x[work[i-3]],x[work[i-3]]+4,X[i]);}
 int R=0,ri[16]{},deg[12]{},one[16]{},F[6]{};
 for(int i=0;i<n;i++){for(int a=0;a<12;a++)deg[a]+=(A[i]>>a)&1;
 for(int j=0;j<i;j++){int z=0,b=0,c=0;for(int k=0;k<3;k++){b+=X[i][k];c+=X[j][k];z+=3*X[i][k]*X[j][k];}
 z=(z+3*b*c+X[i][3]*X[j][3])%7;int vv=(A[i]&A[j])?0:2-z;assert(vv>=0&&vv<=2);R+=vv;ri[i]+=vv;ri[j]+=vv;}}
 if(R<8*n-72)return;for(int i=0;i<n;i++)if(ri[i]>8||R-ri[i]<8*(n-1)-72)return;
 cancel++;
 for(int a=0;a<12;a++){assert(deg[a]<=4);F[deg[a]]++;if(deg[a]==1)for(int i=0;i<n;i++)if((A[i]>>a)&1)one[i]=1;}
 int ymax=accumulate(one,one+n,0);
 for(int y=0;y<=ymax;y++)hist[{n,y,F[1]-y,F[2],F[3],F[4],R}]++;
}
bool go(B W,int d){steps[d]++;if(d==threshold){fin++;emit();return false;}if(d+W.count()<threshold)return false;
 int id[L],color[L],len=0,col=0;B todo=W;while(todo.any()){col++;B reset=todo;while(reset.any()){int i=reset._Find_first();id[len]=i;color[len]=col;len++;todo.reset(i);reset.reset(i);reset&=~N[i];}}
 for(int j=len-1;j>=0;j--){if(d+color[j]<threshold)return false;int i=id[j];work.push_back(i);if(go(W&N[i],d+1))return true;work.pop_back();W.reset(i);}return false;}
int main(int argc,char**argv){threshold=atoi(argv[1]);int k=0;while(cin>>n){assert(n<L);for(int i=0;i<n;i++){cin>>tp[i];for(auto &u:x[i])cin>>u;N[i].reset();}
 for(int i=0;i<n;i++)for(int j=0;j<i;j++){int c=__builtin_popcount(tp[i]&tp[j]);if(c>1)continue;int v=x[i][3]*x[j][3],s=0,t=0;for(int p=0;p<3;p++)s+=x[i][p],t+=x[j][p],v+=3*x[i][p]*x[j][p];v=(v+3*s*t)%7;if(c==1?v!=4:v>2)continue;N[i].set(j);N[j].set(i);}
 B all;for(int i=0;i<n;i++)all.set(i);work.clear();best=0;fin=cancel=0;hist.clear();memset(steps,0,sizeof steps);bool found=go(all,0);for(auto&a:hist){auto [t,y,c1,c2,c3,c4,r]=a.first;cout<<"R "<<t<<" "<<y<<" "<<c1<<" "<<c2<<" "<<c3<<" "<<c4<<" "<<r<<" "<<a.second<<"\n";}cout<<"F "<<fin<<" "<<cancel<<"\n";cout<<"HOST "<<k++<<" "<<n<<" "<<best<<" "<<found<<" "<<accumulate(steps,steps+16,0LL)<<"\n"<<flush;}}
