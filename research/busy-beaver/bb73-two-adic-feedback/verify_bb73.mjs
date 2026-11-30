// Independent finite verifier for the mxym construction. See README for the proof.
const m="2LG1RC0RE_1LA2RB2LF_1LD1RC2RC_2LD1LD1LG_2LD1RE0RE_1RZ0LG1LB_1RB2RC2RE", T=m.replaceAll("_","").match(/.../g).map(x=>[+x[0],x[1]==="R"?1:-1,x[2].charCodeAt(0)-65]);
function run(s="",q=0,cap=1e5,boot=false){const t=new Uint8Array(2*cap+100), b=cap+40;t.set([...s].map(Number),b);let h=b+s.length,l=b,r=h;for(let n=1;n<=cap;n++){let [w,d,u]=T[q*3+t[h]];t[h]=w;h+=d;q=u;l=Math.min(l,h);r=Math.max(r,h);if(q===25||(boot?n===cap:q===4&&t[h]===0)){const a=t.slice(l,r+1),v=Array.from(a).join("").replace(/^0+|0+$/g,""), last=Array.from(a).findLastIndex(x=>x!==0)+l;if(boot||q===25||(h===last+1&&!v.includes("0")))return {n,q,h:h-b,word:v,nonzero:a.reduce((a,b)=>a+(b>0),0)};}}return null;}
function verify() {
  const check=(ok, label)=>{if(!ok)throw new Error(label);};
  const boot=run("",0,129,true);
  check(boot?.q===4 && boot.h===11 && boot.word==="21111121222211","blank boot");
  let cores=0, outers=0;
  for(const X of ["","1","2","212","112211","222121"])
    for(let k=1;k<=10;k++) for(let n=0;n<=28;n++) {
      const input=X+"1"+"2".repeat(k)+"1".repeat(n);
      const expected=k===1 ? X+"2"+"1".repeat(2*n+4) :
        X+"2"+"1".repeat(n+k)+"2".repeat(k-1)+"11";
      const result=run(input,4);
      check(result?.q===4 && result.word===expected,"core: "+input);
      cores++;
    }
  for(let k=1;k<=24;k++) for(let n=2;n<=40;n+=2) {
    const result=run("2".repeat(k)+"1".repeat(n),4);
    if(k%2) check(result?.q===25&&result.nonzero===n+2*k+2,"odd exit: "+[k,n]);
    else {
      const expected="11"+"21".repeat((n+k)/2)+"2".repeat(k-1)+"11";
      check(result?.q===4&&result.word===expected,"even feedback: "+[k,n]);
      check([...expected].filter(t=>t==="2").length===n/2+3*k/2-1,"feedback count");
    }
    outers++;
  }
  for(let m=1;m<=5;m++) {
    let tape="2"+"1".repeat(m)+"211";
    for(let j=0;j<m;j++) {
      const result=run(tape,4);
      check(result?.q===4,"seeded two-adic check");
      tape=result.word;
    }
    check(tape==="22"+"1".repeat(3*2**(m+1)-4),"two-adic exponent");
  }
  return {blankSteps:boot.n,blankWord:boot.word,coreCases:cores,outerCases:outers};
}

console.log(verify());
