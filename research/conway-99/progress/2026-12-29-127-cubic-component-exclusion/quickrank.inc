struct QRank {
 int H[39][39]{},invv[39][78]{},bs[39],nb[39],r=0,cor=0;int mod(int x){return (x%7+7)%7;}
 vector<array<unsigned char,39>> coeff,sig;vector<U> ms;
 void init(G39 const&g,vector<U>const&cols){
  ms=cols;int a[39][39],iv[]={0,1,4,5,2,3,6};for(int i=0;i<39;i++)for(int j=0;j<39;j++)a[i][j]=H[i][j]=mod(27*(i==j)+1-9*int(g[i]>>j&1));
  for(int j=0;j<39;j++){int i=r;while(i<39&&!a[i][j])i++;if(i==39)continue;swap(a[i],a[r]);int d=iv[a[r][j]];for(i=r+1;i<39;i++){int s=d*a[i][j]%7;if(s)for(int k=j;k<39;k++)a[i][k]=(a[i][k]-s*a[r][k]+42)%7;}bs[r++]=j;}
  for(int j=0;j<39;j++)if(find(bs,bs+r,j)==bs+r)nb[cor++]=j;
  for(int i=0;i<r;i++){invv[i][r+i]=1;for(int j=0;j<r;j++)invv[i][j]=H[bs[i]][bs[j]];}
  for(int i=0;i<r;i++){int h=i;while(h<r&&!invv[h][i])h++;if(h==r)abort();swap(invv[i],invv[h]);int si=iv[invv[i][i]];for(int j=0;j<2*r;j++)invv[i][j]=invv[i][j]*si%7;
   for(int k=0;k<r;k++)if(k!=i){int s=invv[k][i];if(s)for(int j=0;j<2*r;j++)invv[k][j]=(invv[k][j]-s*invv[i][j]+42)%7;}}
  for(U m:cols){array<unsigned char,39> vc{},sv{};int tr[39];for(int i=0;i<r;i++){tr[i]=1-9*int(m>>bs[i]&1);}
   for(int i=0;i<r;i++){int v=0;for(int j=0;j<r;j++)v+=tr[j]*invv[j][r+i];vc[i]=mod(v);}
   for(int i=0;i<cor;i++){int v=1-9*int(m>>nb[i]&1);for(int j=0;j<r;j++)v-=vc[j]*H[bs[j]][nb[i]];sv[i]=mod(v);}coeff.push_back(vc);sig.push_back(sv);}
 }
 bool test(vector<int>const&s,vector<int>const&mate){
  int n=cor+(int)s.size(); unsigned char a[32][32]{};if(n>32)abort();for(int i=0;i<(int)s.size();i++){int k=s[i];for(int j=0;j<cor;j++)a[cor+i][j]=a[j][cor+i]=sig[k][j];for(int j=0;j<=i;j++){int v=(i==j?28:1-(mate[i]==j?9:0));U m=ms[s[j]];for(int b=0;b<r;b++)v-=coeff[k][b]*(1-9*int(m>>bs[b]&1));a[cor+i][cor+j]=a[cor+j][cor+i]=mod(v);}}
  int row=0,iv[]={0,1,4,5,2,3,6};for(int j=0;j<n;j++){int i=row;while(i<n&&!a[i][j])i++;if(i==n)continue;if(r+row+1>38)return false;swap(a[i],a[row]);int d=iv[a[row][j]];for(i=row+1;i<n;i++){int t=d*a[i][j]%7;if(t)for(int k=j;k<n;k++)a[i][k]=(a[i][k]-t*a[row][k]+42)%7;}row++;}return true;
 }
};
