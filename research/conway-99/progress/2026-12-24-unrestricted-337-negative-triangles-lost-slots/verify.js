// Node.js, no external packages: local integer prices for the lost-end cuts.
'use strict';
const choose2=n=>n*(n-1)/2;
const eq1=[],eq2=[];let n=0;
for(let t=0;t<=11;t++) for(let d=0;d<=2;d++) for(let a=d;a<=2*d;a++)
 for(let c=Math.max(0,5*t-45);c<=Math.min(t,choose2(t));c++) {
  n++;const x=choose2(t+1)+a-31-c, v=x+Math.max(x,0), h=2*c-t*d;
  const l=6*d+h+v-13*t+94, m=1089+2*h+9*v-135*t;
  if(l<0||m<0) throw Error([t,d,a,c,l,m]);if(!l)eq1.push([t,d,a,c]);if(!m)eq2.push([t,d,a,c]);
 }
console.log('local configurations',n,'first-price equality rows',eq1.length,
 'second-price equality rows',JSON.stringify(eq2));
