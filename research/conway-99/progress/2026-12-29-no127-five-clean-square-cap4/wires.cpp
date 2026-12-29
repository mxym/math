#include<bits/stdc++.h>
using namespace std;using ll=unsigned long long;
int par[6][3],P[36][36],Z[36][36][36];
int sg(int x,int y){return (x/3==y/3)&&x!=y;}
void ini(){array<int,3>v={0,1,2};int k=0;do{copy(v.begin(),v.end(),par[k++]);}while(next_permutation(v.begin(),v.end()));for(int x=0;x<36;x++)for(int y=0;y<36;y++)P[x][y]=(x/6==y/6)+(x%6==y%6);for(int x=0;x<36;x++)for(int y=0;y<36;y++)for(int z=0;z<36;z++)Z[x][y][z]= !((y/6==z/6&&y/6%3!=x/6%3)||(y%6==z%6&&y%6%3!=x%6%3));}
vector<int> wir(const array<int,6>&U,const array<int,6>&V){
 vector<int>ret;int mu[6],nu[6],uv[6],vu[6];
 for(int m=0;m<6;m++){for(int k=0;k<3;k++){mu[k]=3+par[m][k];mu[mu[k]]=k;}
 for(int n=0;n<6;n++){for(int k=0;k<3;k++){nu[k]=3+par[n][k];nu[nu[k]]=k;}
 for(int e=0;e<6;e++){for(int k=0;k<3;k++)uv[k]=3+par[e][k],vu[uv[k]]=k;
 bool ok=1;for(int k=0;k<3;k++)if(!Z[U[k]][U[mu[k]]][V[uv[k]]]||!Z[V[uv[k]]][V[nu[uv[k]]]][U[k]])ok=0;if(!ok)continue;
 for(int f=0;f<6;f++){for(int k=0;k<3;k++)uv[3+k]=par[f][k],vu[uv[3+k]]=3+k;
 ok=1;for(int k=3;k<6;k++)if(!Z[U[k]][U[mu[k]]][V[uv[k]]]||!Z[V[uv[k]]][V[nu[uv[k]]]][U[k]])ok=0;if(!ok)continue;
 for(int k=0;k<6&&ok;k++)for(int l=(k/3)*3;l<(k/3)*3+3;l++){if(P[U[k]][V[l]]+(uv[mu[k]]==l)+(nu[uv[k]]==l)>2)ok=0;}
 if(ok)ret.push_back(((m*6+n)*6+e)*6+f);
 }}}}return ret;}
int main(int ac,char**av){ini();int key,it=0,pass=0,mx=0;ll u,v,tot=0;map<int,int>dist;
 while(cin>>key>>u>>v){array<vector<int>,4>A,B;for(int i=0;i<36;i++){int z=(i/6/3)*2+(i%6/3);if(u>>i&1)A[z].push_back(i);if(v>>i&1)B[z].push_back(i);}
 vector<int> w[2];for(int j=0;j<2;j++){array<int,6>U,V;for(int i=0;i<6;i++){int z=i<3?j:3-j;U[i]=A[z][i%3];V[i]=B[z][i%3];}w[j]=wir(U,V);} int ct=w[0].size()*w[1].size();it++;pass+=ct!=0;tot+=ct;mx=max(mx,ct);dist[min(8,ct?int(log10(ct))+1:0)]++;
 if(ac>1&&ct){cout<<key<<" "<<u<<" "<<v<<" "<<w[0].size();for(int h:w[0])cout<<" "<<h;cout<<" "<<w[1].size();for(int h:w[1])cout<<" "<<h;cout<<"\n";}
 }
 cerr<<"all physical dark/tip capped wirings: "<<tot<<" from "<<pass<<"/"<<it<<" split charts; max per "<<mx<<"\n";for(auto [k,n]:dist)cerr<<k<<":"<<n<<" ";cerr<<"\n"; return 0;}

