using P35=array<CopyR,2>;RG reg[2];vector<P35> pot[6];
bool compatible35(const P35&x,const P35&y,int e){
 if(pc(x[0].m&y[0].m)>2-e||(e&&((x[0].zero&y[0].m)||(y[0].zero&x[0].m))))return false;
 for(int k=0;k<2;k++){auto&a=x[k];auto&b=y[k];long long q=a.q0(reg[k],b)+e*a.scale*reg[k].delta;
 long long c=a.cross(b,q);if(Q(c)*c>Q(a.norm)*b.norm||Q(q)*q>a.energy)return false;}
 return true;
}
bool load35(P35 &x,U m){for(int k=0;k<2;k++)if(!reg[k].allowed(m)||!x[k].prepare(reg[k],m))return false;return true;}
bool reinit35(){for(int i=0;i<2;i++){reg[i]=RG();if(!reg[i].init(35,i))return false;}
 for(int u=0;u<6;u++){pot[u].clear();U core=(a[19+u]&((1u<<19)-1))<<16;
 for(int s=0;s<8;s++)for(int t=8;t<16;t++){U m=core|1ull<<s|1ull<<t;bool ok=1;for(int i=0;i<35;i++)if(pc(K[i]&m)>2-int(m>>i&1)){ok=0;break;}if(!ok)continue;P35 z;if(load35(z,m))pot[u].push_back(z);}
 if(pot[u].empty())return false;}
 for(int it=0;it<6;it++){bool ch=0;for(int u=0;u<6;u++){int put=0;for(auto &x:pot[u]){bool ok=1;for(int v=0;v<6;v++)if(v!=u){bool yes=0;int e=(a[19+u]>>(19+v))&1;for(auto&y:pot[v])if(compatible35(x,y,e)){yes=1;break;}if(!yes){ok=0;break;}}if(ok)pot[u][put++]=x;}
 if(!put)return false;if(put<(int)pot[u].size())ch=1;pot[u].resize(put);}if(!ch)break;}return true;}

