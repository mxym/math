#include <bits/stdc++.h>
using namespace std;using U=uint64_t;const int MOD=101;int iv[101];int red(int n){n%=MOD;return n<0?n+MOD:n;}
struct State{
 U base[36];int inv[36][36],rb;map<U,array<int,37>>pay;
 void setup(U *b){pay.clear();copy(b,b+36,base);int a[36][72]={};for(int i=0;i<36;i++)for(int j=0;j<36;j++){
  a[i][j]=red(27*(i==j)+1-9*int(b[i]>>j&1));a[i][36+j]=i==j;
 }
 rb=0;for(int k=0;k<36;k++){
  int u=rb;while(u<36&&!a[u][k])u++;if(u==36)continue;for(int j=0;j<72;j++)swap(a[u][j],a[rb][j]);
  int w=iv[a[rb][k]];for(int j=0;j<72;j++)a[rb][j]=red(w*a[rb][j]);for(int i=0;i<36;i++)if(i!=rb&&a[i][k]){
   w=a[i][k];for(int j=0;j<72;j++)a[i][j]=red(a[i][j]-w*a[rb][j]);}
  rb++;
 }if(rb==36)for(int i=0;i<36;i++)copy(a[i]+36,a[i]+72,inv[i]);
 }
 array<int,37>& get(U m){auto it=pay.find(m);if(it!=pay.end())return it->second;array<int,37>v={};for(int i=0;i<36;i++){
  int s=accumulate(inv[i],inv[i]+36,0);for(U w=m;w;w&=w-1)s-=9*inv[i][__builtin_ctzll(w)];v[i]=red(s);v[36]+=v[i];}
  return pay[m]=v;
 }
 int get52(U *mask){int mat[52][52]={},n=rb==36?16:52;
  if(rb==36){for(int i=0;i<16;i++){auto&v=get(mask[i]);for(int j=i;j<16;j++){
    int c=27*(i==j)+1-v[36];for(U w=mask[j];w;w&=w-1)c+=9*v[__builtin_ctzll(w)];mat[i][j]=mat[j][i]=red(c);
  }}}else{for(int i=0;i<52;i++)for(int j=i;j<52;j++){bool e=j<36?(base[i]>>j&1):i<36?(mask[j-36]>>i&1):false;mat[i][j]=mat[j][i]=red(27*(i==j)+1-9*e);}}
  int rank=0;for(int j=0;j<n;j++){
   int k=rank;while(k<n&&!mat[k][j])k++;if(k==n)continue;for(int h=j;h<n;h++)swap(mat[k][h],mat[rank][h]);
   int ss=iv[mat[rank][j]];for(int i=rank+1;i<n;i++){int x=red(mat[i][j]*ss);if(!x)continue;for(int h=j+1;h<n;h++)mat[i][h]=red(mat[i][h]-x*mat[rank][h]);mat[i][j]=0;}
   rank++;
  }return rank+(n==16?36:0);
 }
};
int main(){for(int i=1;i<101;i++)for(int j=1;j<101;j++)if(i*j%101==1)iv[i]=j;
 vector<array<U,36>>bb;FILE*fp=fopen("boards36.txt","r");for(;;){array<U,36>b;int n=0;for(U& t:b){unsigned long long u;if(fscanf(fp,"%llx",&u)!=1)break;t=u;n++;}if(!n)break;assert(n==36);bb.push_back(b);}fclose(fp);
 string l;State s;int cur=-1;map<int,int>rnk;int alive=0,count=0;
 while(getline(cin,l)){if(l.empty()||l[0]!='B')continue;istringstream a(l);char mark;int idx,k;U m[16];a>>mark>>idx>>k>>hex;for(auto&w:m)a>>w;if(cur!=idx){s.setup(bb[idx].data());cur=idx;}
  int r=s.get52(m);rnk[r]++;if(r<=44){alive++;cout<<l<<'\n';}count++;
 }
 cerr<<"exact GF101 physical52: "<<count<<" checked, "<<alive<<" rank<=44:";for(auto [r,n]:rnk)cerr<<" "<<r<<":"<<n;cerr<<"\n";
}
