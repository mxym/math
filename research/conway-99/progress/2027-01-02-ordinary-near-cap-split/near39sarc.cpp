#include<bits/stdc++.h>
using namespace std;using U=unsigned long long;using V=vector<U>;U b(int i){return 1ull<<i;}int pc(U a){return __builtin_popcountll(a);}int ff[144][2][26];
vector<V> mask0;V C[7][3];
extern "C" void dsyev_(char*,char*,int*,double*,int*,double*,double*,int*,int*);
struct Case{
 int id,h,seq,u;U K[39]{},forbid[39]{},good[39]{},pos[4]{},neg[4]{},hs[2][3]{};int cap[39][39]{},deg[39]{};
 V out;U satneg[2]{};bool prepare(){
 for(int t=0;t<2;t++)for(int i=0;i<39;i++){int f=i<26?ff[h][t][i]:0;if(f>0)pos[t]|=b(i);if(f<0)neg[t]|=b(i);int r=3*(i==t)-!!(K[t]&b(i))+(t?1:-1)*(i<26?ff[h][0][i]+ff[h][1][i]:0);
 if(r>0)pos[2+t]|=b(i);if(r<0)neg[2+t]|=b(i);}
 for(int i=0;i<39;i++){deg[i]=14-pc(K[i]);for(int j=0;j<i;j++){int k=2-!!(K[i]&b(j))-pc(K[i]&K[j]);if(k<0)return false;cap[i][j]=cap[j][i]=k;if(!k)forbid[i]|=b(j),forbid[j]|=b(i);}}
 for(int t=0;t<2;t++){for(int i=0;i<39;i++)if(!((pos[t]|neg[t])&b(i))){int q=pc(K[i]&pos[t]);if(q!=pc(K[i]&neg[t])||q>2)return false;hs[t][q]|=b(i);}
  for(int i=0;i<39;i++){int h=pc(K[i]&pos[t]),hi=pc(K[i]&hs[t][2]),bl=pc(K[i]&hs[t][0]);if((pos[t]|neg[t])&b(i)){if(hi>2||bl)return false;}else if(hi>(h==0?5:h==1?3:0)||bl>(h==0?3:4))return false;}}
 return true;}
 bool chk(U m){for(U ss=m;ss;ss&=ss-1)if(forbid[__builtin_ctzll(ss)]&m)return false;
 for(int i=0;i<39;i++)if(pc(K[i]&m)>2-!!(m&b(i)))return false;
 for(int t=0;t<2;t++){int z=pc(m&pos[t]);if(z!=pc(m&neg[t])||z>2)return false;
 int a=pc(m&pos[2+t]),n=pc(m&neg[2+t]);if(n!=2+a||a>3)return false;
 int hi=pc(m&hs[t][2]),bl=pc(m&hs[t][0]);if(hi>(z==0?5:z==1?3:0)||bl>(z==0?3:4))return false;}
 return true;}
 struct Need{U who,miss;int d,h[2];U two;unsigned char want[39];};
bool spectral(){
 const int n=39;double H[n*n],v[n],Z[n*n]{},w[4096],one[n]{};int nn=n,l=4096,g=0;char x='V',u='U';
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)H[i+39*j]=(i==j?27:0)+1-9*int(bool(K[i]&b(j)));
 dsyev_(&x,&u,&nn,H,&nn,v,w,&l,&g);if(g)return true;
 for(int k=0;k<n;k++)if(v[k]<-1e-7){
  long long q[n],t=0,ss=0;for(int i=0;i<n;i++){q[i]=llround(20000*H[i+39*k]);t+=27*q[i]*q[i];ss+=q[i];}t+=ss*ss;
  for(int i=0;i<n;i++)for(U a=K[i]&((1ull<<i)-1);a;a&=a-1)t-=18*q[i]*q[__builtin_ctzll(a)];if(t<0)return false;
 }
 for(int k=0;k<n;k++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)Z[i*n+j]+=(v[k]>1e-7?1/v[k]:50)*H[i+n*k]*H[j+n*k];
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)one[i]+=Z[i*n+j];
 double w0=accumulate(one,one+n,0.0);V dst;
 for(U m:out){double wx=w0;for(U s=m;s;s&=s-1){int i=__builtin_ctzll(s);wx-=18*one[i];for(U ss=m;ss;ss&=ss-1)wx+=81*Z[i*n+__builtin_ctzll(ss)];}
  if(wx>28+1e-7){long long q[n],sum=0,inner=0;for(int i=0;i<n;i++){double x=one[i];for(U s=m;s;s&=s-1)x-=9*Z[i*n+__builtin_ctzll(s)];q[i]=llround(128*x);if(abs(q[i])>10000000){dst.push_back(m);goto nextmask;}sum+=q[i];inner+=q[i]*(1-9*int(bool(m&b(i))));}
   __int128 val=28*128*128-256*inner+(__int128)sum*sum;for(int i=0;i<n;i++){
    val+=27*(__int128)q[i]*q[i];for(U a=K[i]&(b(i)-1);a;a&=a-1)val-=18*(__int128)q[i]*q[__builtin_ctzll(a)];}
   if(val<0)goto nextmask;
  }dst.push_back(m);nextmask:;}
 out.swap(dst);return !out.empty();
}

bool proof(){
 int n=out.size(),bb=(n+63)/64;if(!n)return false;using Q=vector<U>;vector<Q>L(39,Q(bb)),HC(6,Q(bb));Q alive(bb,~0ull);if(n%64)alive.back()=b(n%64)-1;
 vector<Need> rr(n);for(int m=0;m<n;m++){auto &r=rr[m];U p=r.who=out[m];r.d=14-pc(p);r.miss=0;r.two=0;for(int i=0;i<39;i++){
 if(p&b(i))L[i][m/64]|=b(m%64);
 int v=2-!!(p&b(i))-pc(p&K[i]);r.want[i]=v;if(v==0)r.miss|=b(i);if(v==2)r.two|=b(i);}
 for(int t=0;t<2;t++){r.h[t]=pc(p&pos[t]);HC[3*t+r.h[t]][m/64]|=b(m%64);}}
 Q keep,ok(bb),forced(bb);vector<Q> common;vector<int> dem;auto include=[&](Q v,int need){if(need||any_of(v.begin(),v.end(),[](U a){return a;})){common.push_back(move(v));dem.push_back(need);}};
 for(int i=2;i<39;i++){include(L[i],deg[i]);for(int j=2;j<i;j++){Q q(bb);for(int k=0;k<bb;k++)q[k]=L[i][k]&L[j][k];include(move(q),cap[i][j]);}}
 for(int t=0;t<2;t++){for(int h:{0,2})include(HC[3*t+h],(h==0?11:8)-pc(hs[t][h]));}
 int loops=0;do{keep=alive;loops++;
 // complete remaining degree/codegree census; max multiplicity one for every column
 for(int i=0;i<(int)dem.size();i++){
  int a=0,c=0;for(int k=0;k<bb;k++){a+=pc(alive[k]&common[i][k]);c+=pc(forced[k]&common[i][k]);}
  if(a<dem[i]||c>dem[i])return false;
  if(a==dem[i])for(int k=0;k<bb;k++)forced[k]|=alive[k]&common[i][k];
  if(c==dem[i])for(int k=0;k<bb;k++)alive[k]&=~common[i][k]|forced[k];
 }
 for(int m=0;m<n;m++)if(alive[m/64]&b(m%64)){
  auto&r=rr[m];ok=alive;ok[m/64]&=~b(m%64);
  for(U ds=r.miss;ds;ds&=ds-1){int i=__builtin_ctzll(ds);for(int k=0;k<bb;k++)ok[k]&=~L[i][k];}
  for(U ds=r.who;ds;ds&=ds-1){int i=__builtin_ctzll(ds);for(U es=(ds&(ds-1));es;es&=es-1){int j=__builtin_ctzll(es);for(int k=0;k<bb;k++)ok[k]&=~(L[i][k]&L[j][k]);}}
  for(int t=0;t<2;t++)if(r.h[t]==2)for(int k=0;k<bb;k++)ok[k]&=~HC[3*t+2][k];
  bool survives=true;int nc=0;for(U ss:ok)nc+=pc(ss);if(nc<r.d)survives=false;
  for(int i=0;i<39&&survives;i++)if(int d=r.want[i]){int a=0;for(int k=0;k<bb&&a<d;k++)a+=pc(L[i][k]&ok[k]);if(a<d)survives=false;}
  for(int t=0;t<2&&survives;t++){
   int z=pc(r.who&hs[t][0]),h=pc(r.who&hs[t][2]),nh=0,nb=0,ny=0;for(int k=0;k<bb;k++){nb+=pc(ok[k]&HC[3*t][k]);ny+=pc(ok[k]&HC[3*t+1][k]);nh+=pc(ok[k]&HC[3*t+2][k]);}
   bool any=false;for(int n0=z;n0<=(r.h[t]==0?3:4);n0++){int n2=n0+(r.h[t]==0?2:r.h[t]==1?-1:-4);int a=n0-z,c=n2-h,l=r.d-a-c;if(a>=0&&a<=nb&&c>=0&&c<=nh&&l>=0&&l<=ny)any=true;}if(!any)survives=false;
  }
  if(!survives){if(forced[m/64]&b(m%64))return false;alive[m/64]&=~b(m%64);}
 }
 // Actual fully forced outside stations cannot be distinct and share three named neighbors.
 if(forced!=Q(bb)){vector<int>ff;for(int k=0;k<bb;k++)for(U a=forced[k];a;a&=a-1)ff.push_back(64*k+__builtin_ctzll(a));if(ff.size()>60)return false;for(int j:ff)for(int i:ff)if(i<j&&pc(out[i]&out[j])>2)return false;}
 }while(keep!=alive);
 int keepn=0;for(U a:alive)keepn+=pc(a);V changed;for(int i=0;i<n;i++)if(alive[i/64]&b(i%64))changed.push_back(out[i]);out.swap(changed);return true;
}

bool gen(){
 for(U m:mask0[id]){int d0=2-pc(m&K[0]),d1=2-pc(m&K[1]);if(min(d0,d1)<0)continue;
 bool bad=false;for(U s=m;s;s&=s-1)if(m&forbid[__builtin_ctzll(s)]){bad=true;break;}if(bad)continue;
 for(int c=0;c<=min({d0,d1,1});c++)for(U a:C[6][d0-c])for(U bb:C[6][d1-c]){
 U q=m|(a<<27)|(bb<<33)|(U(c)<<26);if(chk(q))out.push_back(q);}}
 for(U q:out)for(U s=q;s;s&=s-1)good[__builtin_ctzll(s)]|=q;
 for(int i=0;i<39;i++)for(int j=0;j<i;j++)if(cap[i][j]&&!(good[i]&b(j)))return false;
 return true;}
};
int main(int argc,char**argv){
 for(int x=0;x<64;x++)if(pc(x)<=2)C[6][pc(x)].push_back(x);
 string line,tag;ifstream F("near26hosts.raw"),M("near26masks.raw");int v;
 for(auto &f:ff){getline(F,line);istringstream z(line);z>>tag;for(int i=0;i<26;i++)z>>v;for(auto &t:f)for(auto&a:t)z>>a;}
 while(getline(M,line)){getline(M,line);istringstream z(line);z>>tag;V vv;U q;while(z>>q)if(!(q&3))vv.push_back(q);mask0.push_back(move(vv));}
 long long ix=-1,n=0,k=0;int stop=argc>1?atoi(argv[1]):5000000;int stride=argc>2?atoi(argv[2]):1;
 while(getline(cin,line)){ix++;if(ix%stride)continue;if(n++>=stop)break;Case c;istringstream z(line);z>>c.id>>c.h>>c.seq>>c.u;for(U &v:c.K)z>>v;
 bool ok=c.prepare()&&c.gen()&&c.spectral()&&c.proof();if(ok){k++;cout<<line<<endl;if(argc>3){cout<<"COL";for(U v:c.out)cout<<" "<<v;cout<<endl;}}
 if(n%500==0)cerr<<n<<" good "<<k<<" id "<<c.id<<endl;}
 cerr<<"TOTAL "<<n<<" good "<<k<<endl;
}
