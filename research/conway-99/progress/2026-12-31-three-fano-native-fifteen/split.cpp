#include <cstdio>
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <cassert>
using namespace std;using LL=long long;
constexpr int p=65521,n=26;using V=array<int,n>;
inline int nm(LL a){int x=a%p;return x+(x<0?p:0);}
struct row{int h,mask,f,g,z;V v,w;};struct pin{int a,mask,Z;V w;};
LL dot(const V&v,const V&w){LL z=0;for(int i=0;i<n;i++)z+=LL(v[i])*w[i];return z;}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int k,nr,np;cin>>k;int idx[p],inv[p];fill(idx,idx+p,-1);inv[1]=1;for(int i=2;i<p;i++)inv[i]=nm(p-LL(p/i)*inv[p%i]);vector<int> ms(k);for(int i=0;i<k;i++){cin>>ms[i];idx[ms[i]]=i;}cin>>nr>>np;assert(k==415 && nr==3643 && np==20);vector<row> b(nr);vector<pin> pp(np);
for(auto&x:b){cin>>x.h>>x.mask>>x.f>>x.g>>x.z;for(int&i:x.v)cin>>i;for(int&i:x.w)cin>>i;}for(auto&f:pp){cin>>f.a>>f.mask>>f.Z;for(int&i:f.w)cin>>i;}
vector<unsigned short> XY(nr*nr);vector<char> bad(nr*nr);for(int i=0;i<nr;i++)for(int j=0;j<=i;j++){XY[i*nr+j]=XY[j*nr+i]=nm(1-dot(b[i].v,b[j].w));bad[i*nr+j]=bad[j*nr+i]=__builtin_popcount(b[i].mask&b[j].mask)>2;}
for(int pidx=0;pidx<np;pidx++){auto&f=pp[pidx];assert(f.Z);vector<int> active,X(nr),H(nr),U(nr),UX(nr);for(int i=0;i<nr;i++)if(!(b[i].mask&f.mask)){
 U[i]=nm(-dot(b[i].v,f.w));if(f.Z){UX[i]=nm(LL(U[i])*inv[f.Z]);X[i]=nm(b[i].z-LL(UX[i])*U[i]);H[i]=nm(b[i].h-LL(f.a)*UX[i]);}active.push_back(i);}
 int rr=f.Z?nm(LL(f.a)*f.a*inv[f.Z]):0;
 auto get=[&](int i,int j)->int{
 if(bad[i*nr+j])return -10;int A,S;
 if(f.Z){int B=nm(XY[i*nr+j]-LL(UX[i])*U[j]);A=nm(LL(X[i])*X[j]-LL(B)*B);
  S=nm(LL(rr)*A+LL(H[i])*H[i]*X[j]+LL(H[j])*H[j]*X[i]-2LL*H[i]*H[j]*B);
 }else{int T=XY[i*nr+j],V=b[i].z,W=b[j].z,v=b[i].h,w=b[j].h;
  A=nm(-LL(U[i])*U[i]*W-LL(U[j])*U[j]*V+2LL*U[i]*U[j]*T);
  S=nm(LL(f.a)*f.a*(LL(V)*W-LL(T)*T)-LL(v)*v*U[j]*U[j]-LL(w)*w*U[i]*U[i]+2LL*f.a*v*(LL(T)*U[j]-LL(W)*U[i])+2LL*f.a*w*(LL(T)*U[i]-LL(V)*U[j])+2LL*v*w*U[i]*U[j]);}
 if(!S)return A?-10:-1;int mass=nm(128LL*A*inv[S]*inv[9]);return idx[mass]<0?-10:idx[mass];};
 long long nodes=0,pairs=0,uni=0;int mx=0,first=-1,wm=0;vector<int> witness,st;
 auto dfs=[&](auto&&self,int id,vector<int>&z)->bool{++nodes;int d=st.size();mx=max(mx,d);if(d==5){witness=st;return true;}while(!z.empty()){int i=z.back();z.pop_back();vector<int> next;
 for(int j:z){int m=get(i,j);if(m==-1||m==id)next.push_back(j);}int m=get(i,i);if(m==-1||m==id)next.push_back(i);st.push_back(i);if(self(self,id,next))return true;st.pop_back();}return false;};
 for(int ix=0;ix<(int)active.size();ix++){int i=active[ix];vector<vector<int>> by(k);vector<int> all;for(int jx=ix;jx<(int)active.size();jx++){int j=active[jx];int m=get(i,j);if(m==-1)all.push_back(j);else if(m>=0)by[m].push_back(j);}
 uni+=all.size();for(int id=0;id<k;id++){if(all.empty()&&by[id].empty())continue;auto z=by[id];z.insert(z.end(),all.begin(),all.end());pairs+=z.size();st={i};if(dfs(dfs,id,z)){first=i;wm=ms[id];break;}}if(first>=0)break;}
 cout<<pidx<<" a "<<f.a<<" Z "<<f.Z<<" pool "<<active.size()<<" ab "<<pairs<<" uni "<<uni<<" nodes "<<nodes<<" max "<<mx<<" m "<<wm<<" witness";for(int z:witness)cout<<" "<<z;cout<<"\n"<<flush;}
}
