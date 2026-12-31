#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
int t[40][16],permT[16][40],revT[16],p[5],id[5][16],sg[16]={1,-1,1,-1,-1,1,1,-1,-1,-1,1,1,-1,-1,1,1}; U uni[5],coreN[5][40][16],A[58],X[58]; const U V=(1ull<<58)-1;vector<U> footprint[5][40];long long cc[9]; 
U bit(int i){ return 1ull<<i;} int pop(U u){return __builtin_popcountll(u);}int fst(U u){return __builtin_ctzll(u);}
bool edge(int a,int b){return A[a]&bit(b);} bool deny(int a,int b){return X[a]&bit(b);}
bool setb(int a,int b,int w,bool &ch){if(a==b)return !w;U*F=w?A:X,*G=w?X:A;if(G[a]&bit(b))return 0;if(F[a]&bit(b))return 1;F[a]|=bit(b);F[b]|=bit(a);ch=1;return 1;}
void begin1(){
 for(int f=0;f<5;f++)for(int i=0;i<16;i++){int j=i<4?i:i<6?4+2*((f+4)%5)+(i-4):i<8?4+2*f+(i-6):14+8*f+i-8;id[f][i]=j;uni[f]|=bit(j);}
 for(int f=0;f<5;f++)for(int v=0;v<40;v++){
  for(int i=0;i<16;i++)for(int j=0;j<16;j++)if(t[v][i]>>j&1)coreN[f][v][i]|=bit(id[f][j]);
  for(int z=0;z<(1<<16);z++){if(__builtin_popcount((unsigned)z)>4)continue;int bal=0;U mask=0;for(int i=0;i<16;i++)if(z>>i&1){bal+=sg[i];mask|=bit(id[f][i]);}
   if(bal)continue;
   bool good=true;for(int i=0;i<16&&good;i++)if(__builtin_popcount((unsigned)(t[v][i]&z))>2-(z>>i&1))good=false;
   for(int i=0;i<16&&good;i++)if(z>>i&1)for(int j=i+1;j<16;j++)if(z>>j&1)if(__builtin_popcount((unsigned)(t[v][i]&t[v][j]))>=2-(t[v][i]>>j&1))good=false;
   if(good)footprint[f][v].push_back(mask);
  }
 }
}
bool canonical(){
 for(int d=0;d<16;d++)for(int k=0;k<5;k++){
  for(int i=0;i<5;i++){int y=p[(k+10+revT[d]*i)%5],z=permT[d][y];if(z>p[i])break;if(z<p[i])return false;}
 }
 return true;
}
bool upd(int x,U a,U b,bool&ch){if((a&X[x])||(b&A[x]))return 0;
 for(a&=~A[x];a;a&=a-1)if(!setb(x,fst(a),1,ch))return 0;
 for(b&=~X[x];b;b&=b-1)if(!setb(x,fst(b),0,ch))return 0;
 return 1;
}
bool base(){
 bool ch=0;fill(A,A+58,0);for(int x=0;x<58;x++)X[x]=bit(x);
 for(int f=0;f<5;f++)for(int i=0;i<16;i++)for(int j=0;j<i;j++)if(!setb(id[f][i],id[f][j],t[p[f]][i]>>j&1,ch))return false;
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(!setb(54+i,j,(j==i||j==(i+1)%4),ch))return false;
 return true;
}
bool iter(){
 for(;;){bool ch=0;
  for(int x=0;x<58;x++)if(pop(A[x])>14)return false;
  for(int x=0;x<58;x++)for(int y=0;y<x;y++){int z=pop(A[x]&A[y]);if(z>2-(int)edge(x,y))return false;if(z==2&&!setb(x,y,0,ch))return false;
   if((edge(x,y)&&z==1)||(deny(x,y)&&z==2)){
    if(!upd(x,0,A[y]&~A[x]&~bit(x),ch)||!upd(y,0,A[x]&~A[y]&~bit(y),ch))return false;
   }
   if(y<4){int lim=2-edge(x,y);U alive=A[y]&~X[x];if(pop(alive)<lim)return false;if(pop(alive)==lim&&!upd(x,alive,0,ch))return false;}
  }
  for(int x=4;x<58;x++)for(int f=0;f<5;f++){if(uni[f]&bit(x))continue;U must=A[x]&uni[f],cannot=X[x]&uni[f],common=uni[f],some=0;int cnt=0;
   for(U s:footprint[f][p[f]])if(!(must&~s)&&!(cannot&s)){common&=s;some|=s;cnt++;}
   if(!cnt||!upd(x,common,uni[f]&~some,ch))return false;
  }
  if(!ch)return true;
 }
}
void visit(int i){
 if(i<5){for(int z=0;z<40;z++){
  if(i>0){if((t[z][4]>>5&1)!=(t[p[i-1]][6]>>7&1))continue;}
  if(i==4&&(t[z][6]>>7&1)!=(t[p[0]][4]>>5&1))continue;
  p[i]=z;visit(i+1);
 }return;}
 cc[0]++;if(!canonical())return;cc[1]++;if(!base())return;cc[2]++;if(!iter())return;cc[3]++;for(int z:p)cout<<z<<' ';cout<<'\n';
}
long long ntest=0, nnode=0, nfull=0, ncap=0;
struct Opt{U group;vector<U> values;};
struct Row{
 int x;vector<Opt> ops; U all=V,some=0,targ0,targ1; bool enough=false,unknown=false; int nodes=0; static constexpr int lim=200000;vector<U> vec;bool keep=false;
 Row(int x):x(x){targ0=A[x];targ1=V&~X[x];}
 void recur(int dep,U mask,U used){
  if(enough||unknown)return;if(++nodes>lim){unknown=true;return;}
  for(int j=0;j<4;j++)if(j!=x){int cap=2-edge(x,j);if(pop(mask&A[j])>cap||pop(A[j]&(~used|mask)&~X[x])<cap)return;}
  if(pop(mask)>14)return;
  if(dep==(int)ops.size()){
   for(int y=0;y<58;y++)if(y!=x&&pop(mask&A[y])>2-((mask>>y)&1))return;
   all&=mask;some|=mask;nfull++;if(keep)vec.push_back(mask);else if(all==targ0&&some==targ1)enough=true;return;
  }
  auto &b=ops[dep];U inter=used&b.group;for(U w:b.values)if(!((mask^w)&inter))recur(dep+1,mask|w,used|b.group);
 }
 bool go(bool &ch){
  ntest++;U cov=0;for(int f=0;f<5;f++){cov|=uni[f];
    if(uni[f]&bit(x))continue;
    Opt o;o.group=uni[f];
    for(U s:footprint[f][p[f]])if(!(A[x]&uni[f]&~s)&&!(X[x]&s))o.values.push_back(s);
    if(!o.values.size())return 0;ops.emplace_back(move(o));
  }
  Opt caps;caps.group=15ull<<54;
  for(int sk=0;sk<16;sk++){U w=U(sk)<<54;if(!(A[x]&caps.group&~w)&&!(X[x]&w))caps.values.push_back(w);}
  ops.emplace_back(move(caps));
  sort(ops.begin(),ops.end(),[](auto&a,auto&b){return a.values.size()<b.values.size();});
  U used=A[x]|X[x];recur(0,A[x],used);nnode+=nodes;
  if(unknown){ncap++;return 1;}if(all==V)return 0;return upd(x,all,V&~some,ch);
 }
};
bool stage2(){for(;;){bool ch=0;if(!iter())return false;
 for(int x=4;x<58;x++){Row r(x);if(!r.go(ch))return false;}
 if(!ch)return true;
}}
using Dom=vector<vector<U>>;
bool okpair(int i,U a,int j,U b){
 if(((a>>j)^(b>>i))&1)return 0;
 int c=2-int((a>>j)&1)-pop(a&b);return c>=0 && c<=14-pop(a)&&c<=14-pop(b);
}
bool ac(Dom&d){bool change;do{change=0;for(int i=0;i<58;i++)for(int j=0;j<58;j++)if(i!=j){int k=0;for(U a:d[i]){for(U b:d[j])if(okpair(i,a,j,b)){d[i][k++]=a;break;}}if(!k)return false;if(k<(int)d[i].size()){d[i].resize(k);change=1;}}}while(change);return true;}
long long steps=0; int limnode=10000,term=0,capped=0;
bool solve(Dom d){
 if(steps++>=limnode){capped++;return true;}if(!ac(d))return false;
 int k=-1;for(int i=0;i<58;i++)if(d[i].size()>1&&(k<0||d[i].size()<d[k].size()))k=i;
 if(k<0){term++;return true;} for(U a:d[k]){Dom b=d;b[k]={a};if(solve(move(b)))return true;}return false;
}
int main(int argc,char**argv){
 if(argc!=2)return 2;
 ifstream a("types.txt"),b("syms.txt");for(auto&x:t)for(int&v:x)if(!(a>>v))return 3;for(int i=0;i<16;i++){if(!(b>>revT[i]))return 3;for(int&v:permT[i])if(!(b>>v))return 3;} begin1();string cmd(argv[1]);
 if(cmd=="front"){visit(0);cerr<<"front";for(int j=0;j<4;j++)cerr<<' '<<cc[j];cerr<<endl;return 0;}
 int idx=0,pass=0,middle=0; long long total=0;
 while(cin>>p[0]>>p[1]>>p[2]>>p[3]>>p[4]){
  if(!base())return 4;
  bool alive=stage2();
  if(cmd=="pairs"){if(!alive)return 5;Dom dom(58);bool ch=0,unk=0;for(int i=0;i<4;i++)dom[i]={A[i]};for(int x=4;x<58;x++){Row row(x);row.keep=true;if(!row.go(ch))return 6;unk|=row.unknown;dom[x]=move(row.vec);}if(ch)return 7;steps=0;
  bool first=unk||ac(dom);if(first)middle++;alive=unk||(first&&solve(move(dom)));total+=steps;
  } else if(cmd!="rows")return 8;
  if(alive){for(int z:p)cout<<z<<' ';cout<<'\n';pass++;}idx++;}
 if(cmd=="pairs")cerr<<"pairs "<<idx<<' '<<middle<<' '<<pass<<' '<<total<<' '<<term<<' '<<capped<<' '<<ncap<<endl;
 else cerr<<"rows "<<idx<<' '<<pass<<' '<<ncap<<endl;
}
