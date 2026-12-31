struct R84 {
 int r=0,z=0,det=1,iso=0,n=26,inv[7]={0,1,4,5,2,3,6};int fm[41],rev[26],ix[26],revpivot[26],g[26][26],ga[26][26],v[26][52]={};
 int corr[26][26]={}; U T,phase[26],mate[26],isfar=0;bool ready[74]={};
 struct Slot{int b[26],u[26]={},e0[26],q0=0;};Slot states[74];
 int m7(int x){return (x%7+7)%7;}
 void init(){T=U(a[8])<<16;int cnt=0;for(int i=0;i<41;i++)if(i!=24&&!(T>>i&1)){fm[i]=cnt;rev[cnt]=i;phase[cnt]=K[i]&T;assert(pc(phase[cnt])==2);mate[cnt]=0;each(phase[cnt],[&](int p){mate[cnt]|=K[p]&T;});assert(pc(mate[cnt])==2);isfar|=1ull<<i;cnt++;}assert(cnt==26);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)g[i][j]=ga[i][j]=m7(2+24*(i==j)-3*pc(phase[i]&phase[j])-pc(mate[i]&phase[j])-8*int(K[rev[i]]>>rev[j]&1));
 for(int j=0;j<n;j++){int k=z;while(k<n&&!ga[k][j])k++;if(k==n)continue;ix[z]=j;if(k!=z)for(int t=0;t<n;t++)swap(ga[k][t],ga[z][t]);int w=inv[ga[z][j]];
 for(k=z+1;k<n;k++)if(ga[k][j]){int f=ga[k][j]*w%7;for(int t=j;t<n;t++)ga[k][t]=(ga[k][t]+42-f*ga[z][t])%7;}z++;}
 fill(revpivot,revpivot+n,-1);
 for(int i=0;i<z;i++){revpivot[ix[i]]=i;for(int j=0;j<z;j++)v[i][j]=g[ix[i]][ix[j]];v[i][i+z]=1;}
 for(int c=0;c<z;c++){int j=c;while(j<z&&!v[j][c])j++;assert(j<z);if(c!=j){for(int i=0;i<2*z;i++)swap(v[c][i],v[j][i]);det=7-det;}det=det*v[c][c]%7;int t=inv[v[c][c]];for(int i=0;i<2*z;i++)v[c][i]=t*v[c][i]%7;
 for(j=0;j<z;j++)if(j!=c&&v[j][c]){t=v[j][c];for(int i=0;i<2*z;i++)v[j][i]=(v[j][i]+42-t*v[c][i])%7;}}
 for(int i=0;i<n;i++)if(revpivot[i]<0)for(int j=0;j<z;j++){int f=0;for(int k=0;k<z;k++)f+=g[i][ix[k]]*v[k][z+j];corr[i][ix[j]]=f%7;}
 r=z+14;int d=24-z;iso=d<0?-1:d/2;int sig=(d/2%2==0?1:6)*det%7;if(d>=0&&d%2==0&&sig!=1&&sig!=2&&sig!=4)iso--;
 }
 pair<int,int> desc(U m,int s){
 Slot &b=states[s];if(!ready[s]){ready[s]=true;U key=ss84[s]<<16;
 for(int i=0;i<n;i++)b.b[i]=m7(2-3*pc(key&phase[i])-pc(key&mate[i]));
 for(int i=0;i<z;i++){for(int j=0;j<z;j++)b.u[ix[i]]+=v[i][z+j]*b.b[ix[j]];b.u[ix[i]]%=7;b.q0+=b.u[ix[i]]*b.b[ix[i]];}
 for(int i=0;i<n;i++)if(revpivot[i]<0){int f=b.b[i];for(int k=0;k<z;k++)f-=g[i][ix[k]]*b.u[ix[k]];b.e0[i]=m7(f);}
 }
 int at[16],nm=0;each(m&isfar,[&](int x){at[nm++]=fm[x];});assert(nm<=14);
 int ee=0,sc=0,bx=b.q0-6; // projective code is used only if residual Witt index is at most 1
 if(r>=34)for(int i=0;i<n;i++)if(revpivot[i]<0){int f=b.e0[i];for(int t=0;t<nm;t++)f+=(i==at[t]?-1:corr[i][at[t]]);
 f=m7(f);if(!sc&&f)sc=inv[f];ee=ee*7+(sc*f)%7;}
 for(int i=0;i<nm;i++){int p=at[i],j=revpivot[p];if(j<0)continue;bx-=2*b.u[p];for(int k=0;k<nm;k++){int h=revpivot[at[k]];if(h>=0)bx+=v[j][z+h];}}
 return {ee,m7(bx)};
 }
};

