// Extend the named station set by an actual far slot. On any budget retain (never reject).
long long enodes;int ecap=1600,deepest=0;
bool extfin(vector<vector<U>> ds,int n,int stop){
 if(ds.empty()||n>=stop||++enodes>ecap)return true;
 deepest=max(deepest,n); GS sh;sh.init(n);if(sh.iso<0)return false;
 vector<vector<U>> zn(ds.size());int sel=-1,score=1000000000;bool fst=true;set<U> must;
 for(int v=0;v<(int)ds.size();v++){auto&d=ds[v];int cnt=0,gain=0;set<U> poss;
 for(U m:d){auto [ee,b]=sh.desc(m);int qv=(49-b*sh.det)%7;if((ee&&sh.iso==0)||(b&&sh.r==38)||(sh.r==37&&qv!=0&&qv!=1&&qv!=2&&qv!=4))continue;
 U z=0;bool ok=1;for(int s=0;s<n;s++){int h=2-int(m>>s&1)-pc(K[s]&m);if(h<0){ok=0;break;}if(!h)z|=1ull<<s;}if(!ok)continue;
 U av=sh.r==37?(b==1||b==2||b==4?1:b?2:0):ee;poss.insert(av);
 gain+=ee?2:b?1:0;d[cnt++]=m;zn[v].push_back(z);
 }
 d.resize(cnt);if(!cnt)return false;
 if(sh.iso==1&&!poss.count(0)){if(fst){must=poss;fst=false;}else{set<U> u;set_intersection(must.begin(),must.end(),poss.begin(),poss.end(),inserter(u,u.begin()));must=u;}if(must.empty())return false;}
 int pri=cnt*100-gain*30/cnt;if(pri<score){score=pri;sel=v;}
 }
 if(sh.r>=37){ // full or one-dimensional residue; use a common diagonal type on all remaining stations.
 // The subsequent exact branch checks all signs; no sign choices are made in this early test.
 }
 if(sel<0)return false;
 // Saturated pair capacities among known vertices, independent of choice of root.
 for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
 int rhs=(i==j?14:2-int(K[i]>>j&1))-pc(K[i]&K[j]);if(rhs<0)return false;
 U pair=(1ull<<i)|(1ull<<j);int mn=0,mx=0,remaining=ds.size();
 for(auto& d:ds){--remaining;bool zero=false,one=false;for(U m:d){if((m&pair)==pair)one=true;else zero=true;if(one&&zero)break;}
 mx+=one;mn+=!zero;if(mn>rhs||mx+remaining<rhs)return false;}}
 if(ds[sel].size()>100||enodes>=ecap)return true;
 for(int im=0;im<(int)ds[sel].size();im++){U m=ds[sel][im],zm=zn[sel][im];vector<vector<U>> nd;bool ok=true;
 for(int j=0;j<(int)ds.size();j++)if(j!=sel){vector<U> v;int iw=0;for(U w:ds[j]){int a=pc(w&m);if(a<=2)v.push_back(w);
 if(a<=1&&!(w&zm)&&!(m&zn[j][iw]))v.push_back(w|(1ull<<n));iw++;}if(v.empty()){ok=false;break;}nd.push_back(move(v));}
 if(!ok)continue;K[n]=m;each(m,[&](int i){K[i]|=1ull<<n;});bool viable=extfin(move(nd),n+1,stop);
 each(m,[&](int i){K[i]&=~(1ull<<n);});K[n]=0;if(viable)return true;
 }return false;
}

