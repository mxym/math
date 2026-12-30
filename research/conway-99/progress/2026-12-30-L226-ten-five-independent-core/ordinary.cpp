#include "common.hpp"

int kkshort(int*v){int q=0;for(int j=0;j<8;j++)q+=v[j]*(1+(j>=4));assert(q==0);int gr[8][8]{};for(int i=0;i<4;i++)for(int j=0;j<4;j++){gr[i][j]=i==j?23:((i-j)&1)?-5:2;int field=i==j?0:(i-j+4)%4==2?-1:1;gr[i][j+4]=gr[j+4][i]=7*field+4;}
 auto add=[&](int *w,int n){for(int i=0;i<4;i++)for(int j=0;j<4;j++)gr[i+4][j+4]+=n*w[i]*w[j];};
 auto role=[&](int mask,int n){int w[4];for(int i=0;i<4;i++)w[i]=-int(bool(mask&(1<<i)));add(w,n);};
 for(int j=0;j<10;j++)role(m[j],1);role(15,4);for(int r=0;r<4;r++){int w[4];for(int i=0;i<4;i++)w[i]=i==r?0:((i-r+4)%4==2?-1:1);add(w,1);role(15^(1<<((r+2)%4)),ic[r]);for(int i=0;i<4;i++)role(1<<i,o[r][i]);}for(int t=0;t<6;t++)role(fids[t],ff[t]);
 int s=0;for(int i=0;i<8;i++)for(int j=0;j<8;j++)s+=gr[i][j]*v[i]*v[j];return s;}

int main(int ac,char**av){using LL=long long;assert(ac==2);ifstream pf(av[1]);int N,ng;pf>>N>>ng;assert(N==1356);vector<vector<pair<int,int>>>prices(ng);
 for(auto &v:prices){int n;pf>>n;for(int i=0;i<n;i++){int u,w;pf>>u>>w;v.push_back({u,w});}}
 LL minGap=LLONG_MAX,ncols=0,work=0;int kept=0,shortn=0;int primary=0,extended=0,direct=0,conditional=0,cheap=0;
 for(int z=0;z<N;z++){int jparent,mode,kidx;pf>>jparent>>mode>>kidx;assert(pf);
  assert(jparent==z);for(int i=0;i<10;i++)cin>>c[i]>>m[i];for(int i=0;i<4;i++){cin>>ic[i];for(int&x:o[i])cin>>x;}for(int&x:ff)cin>>x;cin>>Esize;assert(Esize==0&&!cin.fail());init();assert(cnt(pos)==5);

  if(mode==-7){assert(jparent==1048||jparent==1052||jparent==1061);++kept;continue;}
  if(mode==-5){int v[8];for(int &x:v){pf>>x;assert(abs(x)<=1);}assert(kkshort(v)==kidx&&(kidx==16||kidx==24||kidx==26));++shortn;continue;}
  try{auto X=make();ncols+=X.cols.size();vector<pair<int,int>>final; int fcode=0;
   if(mode==0){primary++;final=prices.at(kidx);}
   else{assert((mode==1||mode==2)&&kidx>0);extended++;SU su(X);vector<vector<pair<int,int>>> bank;
    for(int t=0;t<kidx;t++){int j,kind,n;pf>>j>>kind>>n;vector<pair<int,int>> yy;
     if(kind==2){assert(n>=0&&n<bank.size());yy=bank[n];kind=1;}else for(int h=0;h<n;h++){int q,v;pf>>q>>v;yy.push_back({q,v});}
     if(j<0){assert(j==-1&&t+1==kidx&&(mode==2?kind>=10:kind==0));fcode=kind;final=yy;continue;}assert(t+1<kidx);
     if(kind==3){bank.push_back(yy);kind=1;}LL g=su.eliminate(j,kind,yy);work+=su.h.size();if(g){minGap=min(minGap,g);conditional++;}else cheap++;
    }
    if(mode==1)for(int j=su.off;j<X.h.size();j++)X.h[j]=su.h[j-su.off];
    else if(fcode==14)X=jointw(X,su);else if(fcode>=20){int k=fcode-20;X=crosstwo(X,su,k/4,k%4);}else{assert(fcode>=10&&fcode<14);X=extend(X,su,fcode-10).sys;}
   }
   vector<LL>y(X.b.size());LL L=0,R=0;for(auto[r,w]:final){assert(r>=0&&r<X.b.size()&&!y[r]&&(X.eq[r]||w<=0));y[r]=w;L+=y[r]*X.b[r];}for(int j=0;j<X.cols.size();j++){LL v=0;for(auto[r,p]:X.cols[j])v+=p*y[r];R+=max(0LL,v)*X.h[j];}assert(L>R);minGap=min(minGap,L-R);
  }catch(int){assert(mode==-1);direct++;}
 }
 assert(kept==3&&shortn==985);cerr<<"short="<<shortn<<" residual="<<kept<<endl;string tail;assert(!(pf>>tail));assert(!(cin>>tail));
 cout<<"PASS "<<N<<" edgeless domains, "<<primary<<" primary, "<<direct<<" direct, "<<extended<<" extended, "<<ng<<" primary prices; "<<conditional<<" conditional prices + "<<cheap<<" direct deletions; "<<ncols<<" aggregate columns; "<<work<<" candidate partners examined, min strict gap "<<minGap<<endl;
}
