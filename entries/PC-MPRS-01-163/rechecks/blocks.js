"use strict";
// Enumerate supports by binary masks, direct powers. Process one true depth at
// a time; no propagation within a pass, no sliding-window pointer or signed bitset.
const assert=require("node:assert/strict");
function test(m,n,q,capBound,stopAt=7,extended=false){
  const H=3**n,M=m**q,A=extended?capBound:Math.floor(3*(H-M)/(9-m));
  const rows=[],sz=2**q;
  for(let mask=1;mask<2**n;mask++){
    let ones=0;
    for(let x=mask;x;x&=x-1)ones++;
    if(ones!==q)continue;
    const weights=[];
    for(let p=0;p<n;p++)if(mask&(1<<p))weights.push(3**p*m**(q-weights.length-1));
    const E=weights.reduce((x,y)=>x+y,0);
    const D=[];
    for(let w=0;w<sz;w++){
      let d=E;
      for(let t=0;t<q;t++)if(w&(1<<t))d+=weights[t];
      D.push(d);
    }
    D.sort((u,v)=>u-v);
    rows.push({E,D});
  }
  // Sort rows by decreasing E, check only additions enabled in the preceding step.
  rows.sort((x,y)=>y.E-x.E);
  const count=rows.length;
  const values=new Int32Array(count*sz), E=new Int32Array(count);
  for(let i=0;i<count;i++){
    assert(Number.isSafeInteger(rows[i].E)&&2*rows[i].E<2**31);
    values.set(rows[i].D,i*sz);E[i]=rows[i].E;
    assert.equal(E[i]%2,E[0]%2);
  }
  const lev=new Uint8Array(A+1);
  lev[0]=1; // physical entry is true depth + 1
  const steps=[];
  for(let r=1;r<=stopAt;r++){
    let pairs=0;
    for(let i=0;i<count;i++){
      const ei=E[i];
      for(let j=i;j<count;j++){
        const e=(ei-E[j])/2;
        if(e>A)break;
        if(lev[e]!==r)continue;
        pairs++;
        // No sliding pointer. Direct ordered digit pairs, stop at y > x + A.
        const uu=(i+1)*sz,vv=(j+1)*sz;
        for(let u=i*sz;u<uu;u++){
          const x=values[u];
          if(x>A+values[vv-1])break;
          for(let v=j*sz;v<vv;v++){
            const delta=x-values[v];
            if(delta < -A)break;
            if(delta>A)continue;
            const d=delta<0?-delta:delta;
            if(!lev[d])lev[d]=r+1;
          }
        }
      }
    }
    const ranks=new Array(r+1).fill(0);
    let cap=0,missing=0;
    const samples=[];
    for(let d=1;d<H/2;d++){
      let rep=d;
      if(!lev[rep]){
        rep=H-d;
        if(extended&&!lev[rep]){
          let a=H;
          while(a+d<=A&&!lev[a+d]&&!lev[a+H-d])a+=H;
          rep=lev[a+d]?a+d:a+H-d;
        }
        if(rep>A||!lev[rep]){
          missing++;if(samples.length<8)samples.push(d);continue;
        }
      }
      ranks[lev[rep]-1]++;
      if(cap<rep)cap=rep;
    }
    steps.push({r,pairs,missing,cap,ranks,samples});
    console.log(JSON.stringify({m,n,q,A,count,r,pairs,missing,cap}));
    if(missing===0 && cap<=capBound){
      if(!extended)assert((9-m)*cap<=3*(H-M));
      return;
    }
    if(!pairs)break;
  }
  if(!extended)throw Error("coverage failure");
}

for(const m of [4,5]){
  test(m,5,2,m===4?122:121);
  test(m,8,3,3280);
  test(m,11,4,88573);
}
test(5,12,4,383323);
test(4,14,5,2391484);
test(4,15,5,7299794);
test(5,15,5,8203268);
test(5,16,5,31279763);
