#include<bits/stdc++.h>
using namespace std;using U=uint32_t;using V=vector<int>;int pc(U a){return __builtin_popcount(a);}U bt(int i){return 1u<<i;}
struct Core{int wh,seq;U G[26],P[2]{},M[2]{},P1[2]{},N1[2]{},hset[2][3]{},sat[2]{},ban[26]{};int f[2][26];vector<U>cols;
bool node(U m,int i){
 if((P[0]&m)&&pc(P[0]&m)>2||pc(M[0]&m)>2||pc(P[1]&m)>2||pc(M[1]&m)>2)return false;
 for(int v=0;v<26;v++)if(pc(G[v]&m)>2-!!(m&bt(v)))return false;
 for(int t=0;t<2;t++)if(m&bt(t)){if(pc(P1[t]&m)>3||pc(N1[t]&m)>1||sat[t]&m)return false;}
 else if(pc(P1[t]&m)>3) return false; // if root not yet selected, max3 in either case
 return true;}
void gen(U m,int j){
 if(j==26){for(int t=0;t<2;t++){
  int h=pc(P[t]&m);if(h!=pc(M[t]&m))return;
  int n0=pc(m&hset[t][0]),n2=pc(m&hset[t][2]);if(n2>(h==2?0:h==1?3:5)||n0>(h==0?3:4))return;
  int z=!!(m&bt(t)),nr=pc(m&N1[t]),pr=pc(m&P1[t]);if(z&&(pr<2||pr>3||nr>pr-2))return;if(!z&&(pr>3||nr>pr+2))return;
 }cols.push_back(m);return;}
 gen(m,j+1);if(!(ban[j]&m)&&node(m|bt(j),j))gen(m|bt(j),j+1);
}
void run(){
 for(int j=0;j<26;j++)for(int t=0;t<2;t++){int v=f[t][j];if(v>0)P[t]|=bt(j);if(v<0)M[t]|=bt(j);
 int s=3*(j==t)-int(!!(G[t]&bt(j)))+(t?1:-1)*(f[0][j]+f[1][j]);if(s>0)P1[t]|=bt(j);if(s<0)N1[t]|=bt(j);}
 bool ok=true;for(int j=0;j<26;j++)for(int t=0;t<2;t++){if(f[t][j]==0){int h=pc(G[j]&P[t]);if(h!=pc(G[j]&M[t])||h>2)return;hset[t][h]|=bt(j);}
 if((N1[t]&bt(j))&&(N1[t]&G[j]))sat[t]|=bt(j);
 for(int k=0;k<j;k++){int n=2-!!(G[j]&bt(k))-pc(G[j]&G[k]);if(n<0)return;if(!n)ban[j]|=bt(k),ban[k]|=bt(j);}}
 gen(0,0);
}};
int main(int argc,char**argv){ifstream input("near26hosts.raw"),graphs("near26.complete");int F[144][2][26];string line,tag;for(int i=0;i<144;i++){getline(input,line);istringstream s(line);s>>tag;int h;for(int j=0;j<26;j++)s>>h;for(auto &f:F[i])for(int &z:f)s>>z;assert(s);}
 int begin=argc>1?atoi(argv[1]):0,end=argc>2?atoi(argv[2]):10000,idx=-1;
 while(getline(graphs,line)){if(line.substr(0,5)!="CORE ")continue;++idx;if(idx<begin||idx>=end)continue;
 Core t;istringstream s(line);s>>tag>>t.wh>>t.seq;for(U&z:t.G)s>>z;assert(s);copy_n(&F[t.wh][0][0],52,&t.f[0][0]);t.run();
 cout<<"CASE "<<idx<<" "<<t.wh<<" "<<t.seq;for(auto x:t.G)cout<<" "<<x;cout<<"\nMASK";for(auto m:t.cols)cout<<" "<<m;cout<<"\n";
 if(idx%50==0)cerr<<idx<<" "<<t.cols.size()<<"\n";}
}
