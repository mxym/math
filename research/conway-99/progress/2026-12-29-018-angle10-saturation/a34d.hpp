int sa,st,req0;int id[10];long long ncols=0;
int rundeck,ledgerid=0;bool ext34(const Gr&g){
vector<U> vv[83];
 U all=(1ULL<<34)-1,mask10=1023ULL<<16,pm[4]={(st&255)|(31ULL<<16),(sa&65280)|(31ULL<<21),(sa&255)|(31ULL<<21),(st&65280)|(31ULL<<16)};
 U forbid[34]={};int need[34][34],avail[34][34]={};
 for(int i=0;i<34;i++)for(int j=0;j<34;j++){int n=i==j?14-pop(g[i]):2-int(g[i]>>j&1)-pop(g[i]&g[j]);if(n<0)return 0;need[i][j]=n;if(!n)forbid[i]|=1ull<<j;}
 U reqy[83]={},may[83]={};for(int t=0;t<8;++t){
 U ub=0,lb=~0ull;int ki=0,kt=0;
 for(auto y:h2raw[t]){int key=keys[t][ki++];if((flags[t][key]&req0)!=req0)continue;int pr=0;for(int l=0;l<10;l++)pr|=((y>>(id[l]-8))&1)<<l;if(pr!=int((g[26+t]>>16)&1023))continue;ub|=y;lb&=y;kt++;}
 if(!kt)return 0;for(int l=8;l<72;l++){reqy[l]|=(lb>>(l-8)&1)<<t;may[l]|=(ub>>(l-8)&1)<<t;}}
 bool at3[2]={};U root3[2]={},root2[2]={};for(int i=0;i<34;i++)for(int k=0;k<2;k++){if((pm[2*k]|pm[2*k+1])&(1ULL<<i))continue;
 int h=pop(pm[2*k]&g[i]);if(h!=pop(pm[2*k+1]&g[i])||h>3)return 0;if(h==3){if(at3[k])return 0;at3[k]=1;root3[k]|=1ull<<i;}if(h>=2)root2[k]|=1ull<<i;}
 // All field support is included, so root heights are exact in this named graph.
 for(int k=0;k<2;k++)if(at3[k]){int x=__builtin_ctzll(root3[k]);if(g[x]&root2[k])return 0;U six=g[x]&(pm[2*k]|pm[2*k+1]);for(U z=six;z;z&=z-1)if(pop(g[__builtin_ctzll(z)]&six)!=1)return 0;}
 for(int x=8;x<83;x++){if(find(id,id+10,x)!=id+10)continue; U m=x<72?M[x]:0;
 U allowed[34]={};bool seen=0;
 for(int u=0;u<1024;u++){
 U b=m|(U(u)<<16);int h[2];bool ok=1;for(int k=0;k<2;k++){h[k]=pop(b&pm[2*k]);if(h[k]!=pop(b&pm[2*k+1])||h[k]>3||(h[k]==3&&at3[k]))ok=0;}if(!ok)continue;
 U ban=0;for(U z=b;z;z&=z-1)ban|=forbid[__builtin_ctzll(z)];if(ban&b)continue;
 U lim=(~ban>>26)&255;if(x<72)lim&=may[x];int req=reqy[x];if((lim&req)!=req)continue;
 for(int v=lim;;v=(v-1)&lim){if((v&req)==req && (x<72||pc(v)>=2)){
 U w=b|(U(v)<<26);ok=1;for(int k=0;k<2;k++)if((h[k]>=2&&(w&root3[k]))||(h[k]==3&&(w&root2[k])))ok=0;
 U f=ban;for(int z=v;z&&ok;z&=z-1)f|=forbid[26+__builtin_ctz(z)];if(w&f)ok=0;
 for(int j=0;j<34&&ok;j++)if(pop(g[j]&w)>2-int(w>>j&1))ok=0;
 if(ok)for(int k=0;k<2;k++)if(h[k]==3){U six=w&(pm[2*k]|pm[2*k+1]);for(U z=six;z;z&=z-1)if(pop(g[__builtin_ctzll(z)]&six)!=1)ok=0;}
 if(ok){vv[x].push_back(w);seen=1;++ncols;for(U z=w;z;z&=z-1)allowed[__builtin_ctzll(z)]|=w;}
 }if(!v)break;}}
 if(!seen)return 0;for(int i=0;i<34;i++)for(U z=allowed[i];z;z&=z-1)avail[i][__builtin_ctzll(z)]++;
 }
 for(int i=0;i<34;i++)for(int j=0;j<34;j++)if(need[i][j]>avail[i][j])return 0;
 FILE*fp=fopen(("board34-"+to_string(rundeck)+"-"+to_string(ledgerid++)+".txt").c_str(),"w");for(auto r:g)fprintf(fp,"%llu ",(unsigned long long)r);fprintf(fp,"\n");
 for(int i=8;i<83;i++)if(vv[i].size()){fprintf(fp,"%d ",i);for(auto r:vv[i])fprintf(fp,"%llu ",(unsigned long long)r);fprintf(fp,"\n");}fclose(fp);return 1;
}
