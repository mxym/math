#include <bits/stdc++.h>
using namespace std;using U=uint32_t;using V=vector<int>;
int pc(U v){return __builtin_popcount(v);}int lb(U v){return __builtin_ctz(v);}U bt(int i){return U(1)<<i;}
int n,ep[2],cap,FF[35],BB[35],ZZ[35],YY[35],hi[35],must[35],yold[35],upper[35];U A[35],pairmask[35],fp,fn,bp,bn,zp,zn,W,ysupp,ALL,darkA=(7<<6)|(7<<18),darkB=(7<<9)|(7<<21);bool good;long long entries;
int yvalue(U m,bool on){if(!on)return 0;U c=m&darkA,d=m&darkB;if(pc(c)!=1||pc(d)!=1||bool(c&zp)==bool(d&zp))return -2;return (c&zp)?-1:1;}
vector<pair<U,int>> cols;
void dfs(U m,U rem){
 int P=pc(m&fp),N=pc(m&fn),pp=pc(m&bp),nn=pc(m&bn),z=pc(m&zp),t=pc(m&zn);
 if(P>1||N>1||pp>3||nn>3||z>4||t>4)return;
 if(P==N&&pp==nn&&z==t){
 bool e0=m&bt(ep[0]),e1=m&bt(ep[1]);int y=yvalue(m,e0||e1);
 if(!(e0&&e1)&&(!(e0||e1)||z==1)&&y>=-1&&(!(!P&&(m&W)))){
   bool ok=1;for(int i=0;i<n;i++)if(pc(A[i]&m)+((m>>i)&1)>2){ok=0;break;}
   if(ok){int k=pc(m&ysupp)+4-e0-e1-pc(m&A[ep[0]])-pc(m&A[ep[1]]);
   if((y?k==4:(k>=0&&k<=8&&!(k&1))))cols.push_back({m,y});}
 }}
 while(rem){int i=lb(rem);rem&=rem-1;dfs(m|bt(i),rem&pairmask[i]);}
}

int supply(){
 vector<int>d={99-n},lu(1),uu(1);U cm=fp|W;int sy=0,nsy=0;for(int i=0;i<n;i++){sy+=YY[i];nsy+=YY[i]*YY[i];}d.insert(d.end(),{22-pc(cm),-sy,24-nsy});for(int i=0;i<n;i++)d.push_back(14-pc(A[i]));for(int i=0;i<n;i++)d.push_back(4-4*int(bool(cm&bt(i)))-pc(A[i]&cm));
 for(int i=0;i<n;i++){int s=-4*YY[i];for(U v=A[i];v;v&=v-1)s-=YY[lb(v)];d.push_back(s);}
 int pp[31][31]={};for(int i=0;i<n;i++)for(int k=i+1;k<n;k++){pp[i][k]=d.size();d.push_back(2-bool(A[i]&bt(k))-pc(A[i]&A[k]));}
 int nrows=d.size();vector<int> upper(nrows),nupper(nrows);
 auto add=[&](int j,int a,bool bound){if(a>0)upper[j]+=bound?a:100; if(a<0)nupper[j]+=bound?-a:100;};
 for(auto[c,y]:cols){bool b=pc(c)>=3;bool w=!(c&fp);add(0,1,b);add(1,w,b);add(2,y,b);add(3,y*y,b);
 for(U a=c;a;a&=a-1){int i=lb(a);add(4+i,1,b);add(4+n+i,w,b);add(4+2*n+i,y,b);for(U t=a&(a-1);t;t&=t-1)add(pp[i][lb(t)],1,b);}
 }for(int j=0;j<nrows;j++){if(d[j]>upper[j])return 2*j+1;if(-d[j]>nupper[j])return 2*j+2;}return 0;}

int main(int argc,char**argv){string l;while(getline(cin,l)){stringstream ss(l);int orig;U p,nm;ss>>orig>>ep[0]>>ep[1]>>cap>>p>>nm;ss>>hex;U x;n=0;while(ss>>x)A[n++]=x;assert(n<=31);ALL=bt(n)-1;zp=4095;zn=4095<<12;fp=p|3<<26;fn=(nm<<12)|3<<24;bp=3<<26|(zn^(nm<<12));bn=3<<24|(zp^p);W=ysupp=0;good=true;
 for(int j=0;j<n;j++){
  FF[j]=int(bool(bt(j)&fp))-int(bool(bt(j)&fn));BB[j]=int(bool(bt(j)&bp))-int(bool(bt(j)&bn));ZZ[j]=int(bool(bt(j)&zp))-int(bool(bt(j)&zn));
  if(!FF[j]&&!(A[j]&fp))W|=bt(j);
  if(bt(j)&darkA)YY[j]=ZZ[j];else if(bt(j)&darkB)YY[j]=-ZZ[j];else if(ZZ[j]||j==ep[0]||j==ep[1]||j==cap)YY[j]=0;else YY[j]=yvalue(A[j],bool(A[j]&(bt(ep[0])|bt(ep[1]))));
  if(YY[j]<-1)good=false; if(YY[j])ysupp|=bt(j);
 }if(!good){cout<<"-1\n";continue;}
 for(int j=0;j<n;j++){pairmask[j]=0;for(int k=0;k<n;k++)if(j!=k&&pc(A[j]&A[k])+bool(A[j]&bt(k))<2)pairmask[j]|=bt(k);}
 cols.clear();dfs(0,ALL);cout<<supply()<<" "<<cols.size()<<"\n";
}}
