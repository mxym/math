#include <bits/stdc++.h>
using namespace std;
int a[16],p[16],n[16],P[16],N[16],np,nn,xdeg,ydeg,mode;
long long c[10]={};
int pc(int v){return __builtin_popcount(v);}
vector<int> neigh(int len,int *w,int d,int *other,int thresh,int nopp){
 vector<int> r;
 if(!d){r.push_back(0);return r;}
 for(int x=0;x<1<<len;x++)if(pc(x)==d){
 int bits[4]={}; for(int j=0;j<len;j++)if(x>>j&1)for(int b=0;b<4;b++)bits[b]+=w[j]>>b&1;
 if(count(bits,bits+4,d/2)!=4)continue;
 bool fine=true;
 for(int i=0;i<nopp && fine;i++){int count=0;for(int j=0;j<len;j++)if(x>>j&1)count+=pc(other[i]^w[j])<=thresh;if(count>2)fine=false;}
 if(fine)r.push_back(x);
 }
 return r;
}
void eval(){
 c[0]++;for(int k=0;k<16;k++)n[k]=a[k]-p[k];
 for(int k=0;k<16;k++)for(int b=0;b<4;b++)if(!(k>>b&1)){int h=k^(1<<b);if(p[k]+p[h]>2||n[k]+n[h]>2)return;}
 c[1]++;int u=0,v=0; for(int k=0;k<16;k++){for(int j=0;j<p[k];j++)P[u++]=k;for(int j=0;j<n[k];j++)N[v++]=k;}
 int R[16]={},C[16]={};for(int i=0;i<np;i++)for(int j=0;j<nn;j++)if(pc(P[i]^N[j])<=1){R[i]|=1<<j;C[j]|=1<<i;}
 for(int i=0;i<np;i++)for(int j=0;j<i;j++)if(pc(R[i]&R[j])>2)return;
 for(int i=0;i<nn;i++)for(int j=0;j<i;j++)if(pc(C[i]&C[j])>2)return;c[2]++;
 auto X=neigh(nn,N,xdeg,P,1,np),Y=neigh(np,P,ydeg,N,1,nn); if(X.empty()||Y.empty())return;c[3]++;
 for(int xx:X)for(int yy:Y){
 bool good=true;

 for(int i=0;i<np && good;i++)for(int j=0;j<i;j++)if(pc(R[i]&R[j])+((yy>>i&yy>>j)&1)>2)good=false;
 for(int i=0;i<nn && good;i++)for(int j=0;j<i;j++)if(pc(C[i]&C[j])+((xx>>i&xx>>j)&1)>2)good=false;
 if(!good)continue;
 // adjacent x,y reduce common-neighbour budget for x vs each positive (which never adjacent x): y contributes once when P~y.
 if(mode==2){
 for(int i=0;i<np && good;i++)if(pc(xx&R[i])+((yy>>i)&1)>2)good=false;
 for(int i=0;i<nn && good;i++)if(pc(yy&C[i])+((xx>>i)&1)>2)good=false;}
 if(!good)continue;
 c[4]++;for(int w=0;w<16;w++)if(p[w]+n[w^15]>3)good=false;if(good)c[5]++;
 }
}
void gen(int i,int need,int left){
 if(need<0 || need>left)return;
 if(i==16){eval();return;}
 for(p[i]=max(0,a[i]-2);p[i]<=min(2,a[i]);p[i]++)gen(i+1,need-p[i],left-a[i]);
}
int main(int argc,char**args){mode=atoi(args[1]);np=(mode==1?11:10);nn=(mode==1?13:10);xdeg=(mode==2?6:8);ydeg=(mode==2?6:mode==1?0:8);
 int t=0;while(cin>>a[0]){for(int i=1;i<16;i++)cin>>a[i];gen(0,np,np+nn);t++;}
 cerr<<mode<<" boards "<<t;for(int i=0;i<6;i++)cerr<<" "<<c[i];cerr<<"\n";}
