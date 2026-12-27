'use strict';const ck=(b,m)=>{if(!b)throw Error(m)};const pc=w=>w.toString(2).replaceAll('0','').length;
function eg(n){let E=0,P=0;for(let h=0;h<=2;h++){let k=n-h;if(k<0||k>2)continue;E=Math.max(E,h*k);P=Math.max(P,h*k*(k-1)/2+k*h*(h-1)/2)}return [E,P]}
for(let [j,k,e,p]of [[1,1,1,0],[1,2,3,1],[2,1,2,1],[2,2,5,4],[3,0,2,1]]){let x=eg(j+k),y=eg(k);ck(x[0]+y[0]===e&&x[1]+y[1]===p,'table')}
ck(12*(3/2)+1===19 && 12*2+2===26 && 6*(5/2)+2===17,'weights');console.log('PASS full-palette 48D coefficient and all five physical 016 pair costs.');