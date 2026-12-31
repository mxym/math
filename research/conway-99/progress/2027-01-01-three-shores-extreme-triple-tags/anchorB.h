// The sum of the eleven projected blind vectors is an extra globally fixed anchor.
bool anchorB(){
 using I=__int128;I w[11]={},s=0;for(int i=0;i<11;i++){
  for(int j=0;j<11;j++)w[i]+=bp.T[i][j];
  w[i]-=I(9)*bp.D*bp.D*pc(g[28+i]&DB);s+=w[i];
 }
 if(s<0)return false;if(!s){for(I x:w)if(x)return false;return true;}
 const int d=64;I z[11];for(int i=0;i<11;i++){I a=w[i]*d;I b=a>=0?(a+s/2)/s:-((-a+s/2)/s);z[i]=max<I>(-65536,min<I>(65536,b));}
 long long B[11][11];for(int i=0;i<11;i++)for(int j=0;j<11;j++){
  I v=I(d)*d*bp.T[i][j]-d*(z[i]*w[j]+z[j]*w[i])+s*z[i]*z[j];
  if(v>=(I(1)<<60)||v<=-(I(1)<<60))return true;B[i][j]=(long long)v;
 }
 bp.D*=d;memcpy(bp.T,B,sizeof(B));return true;
}

