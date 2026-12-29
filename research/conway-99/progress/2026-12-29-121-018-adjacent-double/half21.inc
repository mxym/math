// All known 18 f and 21 Y. Complete a single external 018 trace and propagate across row options.
long long stat21[6]={};
void half21(int *gv,int *yv){
 int free[10],nf=0,rest[13],nr=0;for(int i=0;i<18;i++)if(invv[i]<0)free[nf++]=i;
 for(int j=0;j<21;j++)if(mp[j]<0)rest[nr++]=j;assert(nf==10&&nr==13);
 int nlast=4-(rx<2),mG=0,nG=0;for(int i=0;i<18;i++)if(gv[i]>0)mG|=1<<i;else if(gv[i]<0)nG|=1<<i;
 int fmask=0;for(int i=0;i<nf;i++)fmask|=1<<free[i];
 int rmask=0;for(int v=0;v<nr;v++)rmask|=1<<rest[v];
 // at this stage only required for structural impossibility; permutations of original twin labels in the same trace are harmless.
 vector<int> opts[13];
 for(int u=0;u<nr;u++){int j=rest[u],yes=0;for(int t=0;t<18;t++)if(invv[t]>=0&&A[j][invv[t]])yes|=1<<t;
  int baseP=0,baseM=0;for(int v=0;v<nr;v++)if(A[j][rest[v]]){baseP+=gg[rest[v]]>0;baseM+=gg[rest[v]]<0;}
  int avail[18];for(int t=0;t<18;t++){
   int y=invv[t];avail[t]=2;if(y>=0){avail[t]-= A[j][y];for(int v=0;v<nr;v++)avail[t]-=A[j][rest[v]]*A[y][rest[v]];}
  }
  for(int ss=fmask;;ss=(ss-1)&fmask){
   int w=ss|yes,fp=bc(w&511),fm=bc(w>>9);
   if(fp==fm&&fp<=3){
    int gp=bc(w&mG)+baseP,gm=bc(w&nG)+baseM;
    bool ok= gg[j]<0 ?(gp==4&&gm==0):gg[j]>0?(gp==0&&gm<=4&&gm+nlast>=4):(gp<=3&&gm<=gp&&gm+nlast>=gp);
    if(ok){for(int t=0;t<18;t++)if(bc(AA[t]&w)>avail[t]-((invv[t]<0)?(w>>t&1):0)){ok=false;break;}}
    if(ok)opts[u].push_back(ss);
   }
   if(!ss)break;
  }
  if(opts[u].empty())return;
 }
 ++stat21[0];
 // For each f-only t, compute its unique allowable sign balance against Y at all 21 sites,
 // exact positive-g degree (all positive sites are in the union) and bound negative-g degree.
 for(int fi=0;fi<10;fi++){int t=free[fi],sq=1<<t,py=0,ny=0;
  for(int i=0;i<18;i++)if(B[t][i]){if(yv[i]>0)py++; if(yv[i]<0)ny++;}
  int lP=bc(AA[t]&mG),lM=bc(AA[t]&nG);bool seen=false;
  // Avoid large vector combinatorics: up to 13 bits among Y-only sites; trace known degree and g.
  int yes=0,may=0;
  for(int u=0;u<13;u++){int mask=0;for(int ss:opts[u]){mask|=1<<!!(ss&sq);if(mask==3)break;}if(mask&2)may|=1<<u;if(mask==2)yes|=1<<u;}
  for(int k=may^yes;;k=(k-1)&(may^yes)){
   int y=py,z=ny,p=lP,m=lM;int ww=k|yes;
   while(ww){int v=__builtin_ctz(ww),j=rest[v];ww&=ww-1;y+=Y[j]>0;z+=Y[j]<0;p+=gg[j]>0;m+=gg[j]<0;}
   if(z==y+2 && (gv[t]<0?(p==4&&!m):gv[t]>0?(!p&&m<=4&&m+nlast>=4):(p<=3&&m<=p&&m+nlast>=p))){seen=true;break;}
   if(!k)break;
  }if(!seen)return;
 }
 ++stat21[1];
}
