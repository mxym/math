#include "common.hpp"
void ck(int y,U S){for(int j=0;j<18;j++){int d=cnt(a[j]);if(d>14||depI(j)<cnt(a[j]&leaf)||depI(j)>14-cnt(a[j]&~leaf))return;
 for(int h=0;h<4;h++)if(cnt(a[j]&neg[h])>quota(j,h)||cnt(a[j]&~neg[h])>14-quota(j,h)||iso(j,h)&&(a[j]&neg[h]))return;
 for(int k=0;k<j;k++)if(cnt(a[j]&a[k])>2-int(a[j]>>k&1))return;}
 // count each actual O-neighbor pair after subtracting contacts on square+leaves
 int demand[10][4],limit[10][4],icnt[10];for(int j=0;j<10;j++){for(int h=0;h<4;h++){demand[j][h]=quota(j,h)-cnt(a[j]&neg[h]);limit[j][h]=2-int(a[j]>>(10+h)&1)-cnt(a[j]&a[10+h]);}icnt[j]=depI(j)-cnt(a[j]&leaf);}
 auto kvalid=[&](int r,int mask,U l){if(r>=0)l|=B(10+r);
  for(int h=0;h<4;h++){int d=4*(1-((mask>>h)&1))+cnt(l&bp[h]);if(cnt(l&neg[h])>d||cnt(l&~neg[h])>14-d)return false;
   if((mask>>h&1)&&((r<0||r==h)&&(l&neg[h])))return false;}
  for(int i=0;i<18;i++){if(cnt(l&a[i])+int(l>>i&1)>2)return false;
   if((l>>i&1)&&i<10){for(int h=0;h<4;h++)if((mask>>h&1)&&(!demand[i][h]||iso(i,h)))return false;if(r>=0&&!limit[i][r])return false;}}
  int w=(r>=0)-cnt(mask),di=8+4*w+2*cnt(l&pos)-cnt(l&1023)-2*!!(l&1);
  if(di<0||di%2||di/2>14-cnt(l))return false;
  if(w==-2)for(U g=l&1023;g;)if(!icnt[pop(g)])return false;
  return true;};
 int i0=0;for(int j=0;j<10;j++)for(int k=0;k<j;k++){int v=2-int(a[j]>>k&1)-cnt(a[j]&a[k]);if(!v)continue;
 U l=B(j)|B(k);int ct=0;for(int r=0;r<4;r++){int mask=15^B((r+2)%4);if(ic[r] && kvalid(r,mask,l))ct+=ic[r];for(int h=0;h<4;h++)if(o[r][h]&&kvalid(r,B(h),l))ct+=o[r][h];}
 if(kvalid(-1,0,l))ct+=51;for(int g=0;g<6;g++)if(ff[g]&&kvalid(-1,fids[g],l))ct+=ff[g];if(ct<v)return;}
 ++nn;printf("%d %d %u",bi,y,S);for(int i=0;i<10;i++)printf(" %u",a[i]&1023);puts("");}
void match(int y,U S,U rest){if(!rest){ck(y,S);return;}int i=pop(rest);for(U v=rest;v;){int j=pop(v);edge(i,j);match(y,S,rest^B(j));del(i,j);}}
int main(){while(scanf("%d%d",&c[0],&m[0])==2){for(int i=1;i<10;i++)scanf("%d%d",c+i,m+i);for(int i=0;i<4;i++){scanf("%d",ic+i);for(int h=0;h<4;h++)scanf("%d",o[i]+h);}for(int &f:ff)scanf("%d",&f);
 ++bi;fill(a,a+18,0);pos=0;for(int h=0;h<4;h++){neg[h]=leaf|B(10+(h+2)%4);bp[h]=B(10+(h+1)%4)|B(10+(h+3)%4);edge(10+h,10+(h+1)%4);edge(10+h,14+h);edge(10+(h+1)%4,14+h);}
 for(int i=0;i<10;i++){if(c[i]>=0)edge(i,10+c[i]);if(!m[i])pos|=B(i);for(int h=0;h<4;h++)if(m[i]>>h&1)neg[h]|=B(i);}
 for(U S=pos;S;S=(S-1)&pos)if(cnt(S)==4){for(U q=S;q;)edge(0,pop(q));for(int y=1;y<10;y++)if(!(S>>y&1)){U R=1022^S^B(y);int k=cnt(R&pos),ep=(pos>>y)&1;if(8-2*k-3*ep<4)continue;for(U q=R;q;)edge(y,pop(q));match(y,S,1022^B(y));for(U q=R;q;)del(y,pop(q));}for(U q=S;q;)del(0,pop(q));}}
 fprintf(stderr,"profiles %d open %ld\n",bi,nn);}
