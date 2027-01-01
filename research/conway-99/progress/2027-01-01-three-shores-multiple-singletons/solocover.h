// Exact row/column support test on 39+ physically named sites. Each hidden singleton has a unique three-shore tuple.
bool support(int limit=64){
 vector<U> poss;for(int t=0;t<128;t++)if(freq[t]){auto vs=raregen(t);for(auto&v:vs)poss.push_back(v.v);}
 const int h=poss.size(),maxr=n*n+343+128;vector<vector<int>> lists(maxr),word(h);vector<int> rhs(maxr,-2),done(maxr),rem(maxr);vector<int8_t> state(h,-1);
 for(int i=0;i<n;i++)for(int j=i;j<n;j++)rhs[i*n+j]=M[i][j];
 for(int t=0;t<128;t++)rhs[n*n+343+t]=freq[t];
 auto reg=[&](int j,int r){lists[r].push_back(j);word[j].push_back(r);rem[r]++;};
 for(int a=0;a<h;++a){U v=poss[a];for(U s=v;s;s&=s-1){int i=at(s);for(U b=s;b;b&=b-1)reg(a,i*n+at(b));}
 int t=(v>>21)&127;reg(a,n*n+343+t);int ix=at(v&127)*49+at((v>>7)&127)*7+at((v>>14)&127);reg(a,n*n+ix);rhs[n*n+ix]=-1;
 } // nonnegative rhs means equality; -1 is <=1; -2 is unused.
 for(int round=0;round<limit;round++){
 bool change=false;
 for(int j=0;j<maxr;j++){int b=rhs[j];if(b<-1)continue;
 if(b<0?done[j]>1:(done[j]>b||done[j]+rem[j]<b))return false;
 int force=-1;
 if(b>=0&&done[j]+rem[j]==b)force=1;
 if(done[j]==(b<0?1:b))force=0;
 if(force<0||!rem[j])continue;
 for(int a:lists[j])if(state[a]<0){state[a]=force;change=true;for(int t:word[a]){done[t]+=force;rem[t]--;}}
 }if(!change)break;
 }return true;
}
