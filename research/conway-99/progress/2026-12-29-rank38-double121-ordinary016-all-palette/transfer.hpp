struct YField {Col hp=0,hn=0;int xp=0,xn=0,s=0,hi=0,ep=0,en=0;};
struct Transfer {
 YField y[4];int ny=0,known=0,fixed[39],fH[39]{};bool good=false;vector<int> fo[39];
 static bool legal(YField const&v,int a,int pp,int nn){if(pp-nn!=-4*a)return false;return !a? pp<=2*v.s/5:(a>0?pp:nn)<=v.hi;}
 Transfer(Native const&M,int f[16],A39 const&H){int xp=0,xn=0;fill(fixed,fixed+39,-1);
 for(int r=0;r<16;r++){int sign=(r==0||(r>=5&&r<12))?1:-1;if(f[r]<0){(sign>0?xp:xn)|=1<<r;}else{fixed[f[r]]=r;fH[f[r]]=sign;known|=1<<r;}}
 for(int d=0;d<2;d++){int z[39]={},j2=0;for(int i=3;i<27;i++)z[i]=(H[i]>>(30+6*d)&7)?1:-1;for(int i=0;i<6;i++)z[27+6*d+i]=i<3?2:-2;
 for(int i=0;i<39;i++)j2+=fH[i]*z[i];assert(j2%2==0);int j=abs(j2)/2;if(j>3)return;if(!j)for(int i=27+6*d;i<33+6*d;i++)if(fH[i])return;
 for(int sg:{1,-1}){if(j&&sg*j2<=0)continue;auto&a=y[ny++];a.s=14-j;a.hi=min(j==0?4:99,(a.s*a.s-19*a.s+99)/5);a.xp=xn;a.xn=xp;
 for(int i=0;i<39;i++){int ds=(i==0?3:-int(H[i]&1))-(i==1?3:-int(H[i]>>1&1));int ts=sg*z[i]+ds;assert(ts%2==0);int v=ts/2-fH[i];if(abs(v)>1)return;if(v>0)a.hp|=1ULL<<i;if(v<0)a.hn|=1ULL<<i;}
 if(pop(a.hp)+pop(a.xp)!=a.s||pop(a.hn)+pop(a.xn)!=a.s)return;
 for(int i=0;i<39;i++){if(a.hp>>i&1)a.ep+=pop(H[i]&a.hp);if(a.hn>>i&1)a.en+=pop(H[i]&a.hn);}a.ep/=2;a.en/=2;if(max(a.ep,a.en)>a.hi)return;}}
 int lb[4][2]{},ub[4][2]{};
 for(int i=0;i<39;i++){int inner=0;for(int t=0;t<16;t++)if(f[t]>=0&&(H[i]>>f[t]&1))inner|=1<<t;int col[4][2],mn[4][2],mx[4][2]{};for(int d=0;d<ny;d++){mn[d][0]=mn[d][1]=100;col[d][0]=pop(H[i]&y[d].hp);col[d][1]=pop(H[i]&y[d].hn);}
 auto accept=[&](int m){if((m&known)!=inner)return;int cc[4][2];for(int d=0;d<ny;d++){auto&a=y[d];cc[d][0]=pop(m&a.xp);cc[d][1]=pop(m&a.xn);int v=int(a.hp>>i&1)-int(a.hn>>i&1);if(!legal(a,v,col[d][0]+cc[d][0],col[d][1]+cc[d][1]))return;}fo[i].push_back(m);for(int d=0;d<ny;d++)for(int k=0;k<2;k++)mn[d][k]=min(mn[d][k],cc[d][k]),mx[d][k]=max(mx[d][k],cc[d][k]);};
 if(fixed[i]<0)for(int m:M.q)accept(m);else accept(M.g[fixed[i]]);if(fo[i].empty())return;for(int d=0;d<ny;d++){int s=y[d].hp>>i&1?0:y[d].hn>>i&1?1:2;if(s<2){lb[d][s]+=mn[d][s];ub[d][s]+=mx[d][s];}}}
 for(int d=0;d<ny;d++){lb[d][0]+=y[d].ep;ub[d][0]+=y[d].ep;lb[d][1]+=y[d].en;ub[d][1]+=y[d].en;int lo=max(lb[d][0],lb[d][1]);if(y[d].s==14)lo=max(lo,2);if(lo>min({y[d].hi,ub[d][0],ub[d][1]}))return;}
 good=true;
 }
 bool outside(int r,Col m,Native const&M)const{for(int d=0;d<ny;d++){auto&a=y[d];int v=a.xp>>r&1?1:-1;int pp=pop(m&a.hp)+pop(M.g[r]&a.xp),nn=pop(m&a.hn)+pop(M.g[r]&a.xn);if(!legal(a,v,pp,nn)||(v==1&&a.ep+pp>a.hi)||(v==-1&&a.en+nn>a.hi))return false;}return true;}
};
