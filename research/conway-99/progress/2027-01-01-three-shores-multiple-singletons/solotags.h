// If all hidden D marks are null/unary, their populations and all named-to-class margins are exact.
// Return only necessary conditions on a single physical incidence matrix V and its one-step image W.
bool unarycheck(){
 for(int m=1;m<128;m++)if(pc(m)>1&&freq[m])return true;
 int a[60][8],cnt[8],w[60][8],TT[60][60];int ix[8]={21,22,23,24,25,26,27,-1};
 for(int c=0;c<8;c++)cnt[c]=freq[c<7?1<<c:0];
 for(int i=0;i<n;i++){
  a[i][7]=M[i][i];w[i][7]=14*M[i][i];
  for(int j=0;j<n;j++){
   w[i][7]-=M[i][j];int t=2*M[j][j]-M[i][j];for(U v=g[i];v;v&=v-1)t-=M[at(v)][j];
   if(t<0)return false;TT[i][j]=t;
  }
 }for(int i=0;i<n;i++)for(int c=0;c<8;c++){
  if(c<7){a[i][c]=M[ix[c]][i];a[i][7]-=a[i][c];w[i][c]=TT[ix[c]][i];w[i][7]-=w[i][c];}
  if(a[i][c]<0||a[i][c]>cnt[c]||w[i][c]<0||w[i][c]>2*cnt[c]-a[i][c])return false;
 }
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
  int lo=0,hi=0,wl=0,wh=0;
  for(int c=0;c<8;c++){
   int x=a[i][c],y=a[j][c],s=w[j][c],v=cnt[c];
   int ml=max(0,x+y-v),mh=min(x,y);
   lo+=ml;hi+=mh;
   // w_j<=2-v_j; conditioned also on v_i, unseen D common neighbours may lower it further.
   wl+=max(0,s-2*(v-x)+y-mh);wh+=min(s,2*x-ml);
  }
  if(M[i][j]<lo||M[i][j]>hi||TT[i][j]<wl||TT[i][j]>wh)return false;
 }
 return true;
}
