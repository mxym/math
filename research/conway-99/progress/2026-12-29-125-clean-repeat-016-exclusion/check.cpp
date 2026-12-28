#include <array>
#include <vector>
#include <cstdint>
#include <cstdio>
#include <algorithm>
#include <string>
#include <cstdlib>
#include <cassert>
using namespace std;
using ui=unsigned;
int pc(ui v){return __builtin_popcount(v);}
int colmask[5][8]={{53,77,83,106,154,166,169,212},{85,90,102,105,141,147,170,180},{58,86,89,101,149,163,172,202},{86,89,101,106,149,154,163,172},{85,90,102,105,150,153,165,170}};
struct Term{short r;short v;};struct Col{vector<Term> term;int typ;};
struct Model{
 int b[260]={},cnt[20],goal;ui a[20]={},zsign[2]={},psign[2]={};vector<Col> cl;int ids[20][20];
 void edge(int s,int t){a[s]|=1u<<t;a[t]|=1u<<s;}
 void setup(int di,int* xs){for(int j=0;j<8;j++)for(int i=0;i<8;i++)if(colmask[di][j]>>i&1)edge(i,j+8);
  for(int k=0;k<4;k++)for(int j=0;j<16;j++)if(xs[k]>>j&1)edge(j,16+k);
  edge(16,17);edge(18,19);
  int v=xs[0]|xs[1]|xs[2]|xs[3];
  psign[0]=983040u|((~v)&255);psign[1]=983040u|((~v)&65280);zsign[0]=v&65280;zsign[1]=v&255;
 }
 int nureq(ui mask,int t,int s){return 4*s+2+pc(mask&psign[t])-pc(mask&zsign[t]);}
 string make(int di,int* xs){
  setup(di,xs);int nr=0;for(int j=0;j<20;j++)for(int k=j+1;k<20;k++){
   ids[j][k]=ids[k][j]=nr;b[nr++]=2-((a[j]>>k)&1)-pc(a[j]&a[k]);}
  int nc[2]={},z2[2]={},heights[3]={},eext=0;
  for(int j=0;j<20;j++){
   b[190+j]=14-pc(a[j]);int s[2];for(int k=0;k<2;k++){
    s[k]=int(psign[k]>>j&1)-int(zsign[k]>>j&1);
    int pp=pc(a[j]&psign[k]);
    if((s[k]==0&&pp>2)||(s[k]==-1&&(pp<2||pp>4)))return "centers";
    z2[k]+=((s[k]==0&&pp==2)||(s[k]==-1&&pp==4));
   }
   int v=nureq(a[j],0,s[0]);if(v!=nureq(a[j],1,s[1]))return "balance";
   b[210+j]=v;
   if(s[0]==-1)eext+=v;
   if(j>=16)heights[pc(xs[j-16]&255)]++;
  }
  int ca[4]={10,3,19,47};for(int t=0;t<4;t++)b[230+t]=ca[t];
  b[234]=2*(5-eext);b[235]=2-z2[0];b[236]=2-z2[1];
  b[237]=11-heights[0];b[238]=64-heights[1];b[239]=8-heights[2];goal=240;
  for(int i=0;i<goal;i++)if(b[i]<0)return "negative";
  for(int j=0;j<20;j++)if(b[210+j]>b[190+j])return "deg";
  ui all=1048575;
  vector<ui> support;
  for(ui p=0;p<256;p++)if(pc(p)<=2)for(ui n=0;n<256;n++)if(pc(n)==pc(p)){
   ui m=p|(n<<8);
   bool ok=true;for(int j=0;j<16;j++)if(pc(m&a[j])>2-int(m>>j&1)){ok=false;break;}
   if(ok)support.push_back(m);
  }
  for(int t=0;t<4;t++){
   int h=t==0?2:t<=2?1:0;int s=t<=1?-1:0;
   for(ui xm=0;xm<16;xm++)if(pc(xm)==h)for(ui fm:support){
    ui m=fm|(xm<<16);int pp[2]={pc(m&psign[0]),pc(m&psign[1])},zw=pc(fm&255);
    if((s==0&&(pp[0]>2||pp[1]>2))||(s==-1&&(min(pp[0],pp[1])<2||max(pp[0],pp[1])>4)))continue;
    int nu=nureq(m,0,s);if(nu!=nureq(m,1,s)||nu<0||nu>14-pc(m))continue;
    vector<Term> r;bool ok=true;
    r.push_back({short(230+t),1});r.push_back({short(237+zw),1});
    if(s==-1&&nu)r.push_back({234,short(nu)});
    for(int k=0;k<2;k++)if((s==0&&pp[k]==2)||(s==-1&&pp[k]==4))r.push_back({short(235+k),1});
    for(int j=0;j<20&&ok;j++){
      if(pc(m&a[j])>2-int(m>>j&1)){ok=false;break;}
      if(!(m>>j&1))continue;
      r.push_back({short(190+j),1});if(s==-1)r.push_back({short(210+j),1});
      if(s==-1)for(int k=0;k<2;k++){
        if(((psign[k]>>j)&1)&&(m&a[j]&zsign[k]))ok=false;
        if(((zsign[k]>>j)&1)&&(m&a[j]&psign[k]))ok=false;
      }
      for(int k=j+1;k<20;k++)if(m>>k&1)r.push_back({short(ids[j][k]),1});
    }
    if(!ok)continue;
    for(Term tr:r)if(tr.v>b[tr.r]){ok=false;break;} // Integer multiplicity: one would already exceed a nonnegative margin.
    if(ok)cl.push_back({move(r),t});
   }
  }
  vector<int> counts(goal);
  for(auto &c:cl)for(auto z:c.term)counts[z.r]++;
  for(int j=0;j<goal;j++)if(b[j]>0&&!counts[j])return "uncovered";
  return "live";
 }
 void dump(){
  printf("%d %d\n",goal,int(cl.size()));for(int i=0;i<goal;i++)printf("%d ",b[i]);printf("\n");
  for(auto &c:cl){for(auto p:c.term)printf("%d:%d ",p.r,p.v);printf("\n");}
 }
};
int main(){
 int ncase;assert(scanf("%d",&ncase)==1 && ncase==11890);
 long long cases[5]={},labs[5]={},tail[5]={},columns=0,terms=0,least=-1000000000;
 for(int ix=0;ix<ncase;ix++){
  int d,m,xs[4],ct;assert(scanf("%d%d%d%d%d%d%d",&d,&m,&xs[0],&xs[1],&xs[2],&xs[3],&ct)==7);
  assert(0<=d&&d<5&&m>0);cases[d]++;labs[d]+=m;Model a;string why=a.make(d,xs);
  if(why!="live"){assert(ct==0);continue;}
  assert(1<=ct&&ct<=240);int q[240]={};
  for(int t=0;t<ct;t++){int j,y;assert(scanf("%d%d",&j,&y)==2);assert(j>=0&&j<240&&!q[j]&&y&&abs(y)<=1000000000);q[j]=y;}
  long long right=0;for(int k=0;k<a.goal;k++)right+=1LL*q[k]*a.b[k];assert(right<0);
  for(auto &c:a.cl){long long w=0;for(auto it:c.term)w+=1LL*q[it.r]*it.v;assert(w>=0);}
  least=max(least,right);tail[d]++;columns+=(int)a.cl.size();terms+=ct;
 }
 int end;assert(scanf("%d",&end)==EOF);
 long long ct=0,nn=0,rr=0;for(int j=0;j<5;j++){ct+=cases[j];nn+=labs[j];rr+=tail[j];printf("deck %d orbits %lld labeled %lld strict %lld\n",j,cases[j],labs[j],tail[j]);}
 assert(ct==11890&&nn==141840&&rr==1316);
 // Three binary words contribute 0 or 2 to the sum of their three distances at each bit.
 for(int a=0;a<256;a++)for(int b=a+1;b<256;b++)if(pc(a^b)>=6)for(int c=b+1;c<256;c++)assert(pc(a^c)<6||pc(b^c)<6);
 printf("PASS: %lld charts, %lld orbits, %lld integer prices, %lld exterior columns, %lld signed terms, least strict gap %lld; clean fiber <= 2.\n",nn,ct,rr,columns,terms,-least);
}
