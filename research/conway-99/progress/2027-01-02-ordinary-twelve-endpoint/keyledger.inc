using L=__uint128_t;
L bits[16384],priv[24];int pairid[14][14];
void init(){int q=0;for(int i=0;i<14;i++)for(int j=0;j<i;j++)pairid[i][j]=pairid[j][i]=q++;
for(int m=0;m<16384;m++){L u=0;for(int i=0;i<14;i++)if(m>>i&1)for(int j=0;j<i;j++)if(m>>j&1)u|=(L)1<<pairid[i][j];bits[m]=u;}}
int pp(L a){return pc(U(a))+pc(U(a>>64));}
bool ledger(){
 L tot=0,dup=0;int loads[14]{},ids[24],l=0;
 for(int i=0;i<12;i++)ids[l++]=S[i]|8192;
 for(int a:chosen)ids[l++]=Cs[a].mask;
 for(int j=0;j<l;j++){int b=ids[j];dup|=tot&bits[b];tot|=bits[b];for(int r=b;r;r&=r-1)loads[lo(r)]++;}
 if(pp(tot)+l>84)return false;
 int blocked=0;for(int i=0;i<14;i++){if(loads[i]>12)return false;if(loads[i]==12)blocked|=1<<i;}
 for(int j=0;j<l;j++){L choices=bits[ids[j]&~blocked]&~dup;if(!choices)return false;}
 return true;
}

