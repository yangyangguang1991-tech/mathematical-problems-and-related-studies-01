"use strict";
// Table verification and the independent tests at positive delays.
// Work in doubled coordinates F = sum of (3b-1 or 3b+1) times place weights.
// No half-integer alphabet or subtraction of a parity correction is required.
const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
function supports(m,b,n,q,emit){
  const N=2**n,R=2**q;
  for(let mask=0;mask<N;mask++){
    let bits=0;
    for(let i=mask;i;i&=i-1)bits++;
    if(bits!==q)continue;
    const w=[];
    for(let i=0;i<n;i++)if((mask>>i)&1)w.push(3**i*m**(q-w.length-1));
    const E=w.reduce((x,y)=>x+y,0);
    const F=new Int32Array(R);
    const bound=(3*b+1)*E;assert(bound<2**31);
    F[0]=(3*b-1)*E;
    for(let a=0;a<q;a++)for(let j=0;j<2**a;j++)F[j+2**a]=F[j]+2*w[a];
    assert.equal(F[R-1],bound);
    emit(E,F);
  }
}
function correction(m,b,t,n,reference){
  const H=3**n,q=4,M=m**q,G=[];
  supports(m,b,n,q,(E,F)=>G.push({E,F}));
  const bound=Math.ceil(Math.max(...G.map(a=>a.F.at(-1)))/2);
  const ranks=new Uint8Array(1+bound);ranks[0]=1;
  for(let depth=1;depth<=12;depth++){
    let changed=0;
    for(let i=0;i<G.length;i++)for(let j=0;j<=i;j++){
      const x=G[i],y=G[j],required=t*Math.abs(x.E-y.E)/2;
      if(ranks[required]!==depth)continue;
      for(let u=0;u<16;u++)for(let v=0;v<16;v++){
        const d=Math.abs(x.F[u]-y.F[v])/2;
        if(ranks[d]===0){ranks[d]=depth+1;changed++;}
      }
    }
    if(!changed)break;
  }
  let R=0,tailDepth=0;
  while(ranks[R+1]){R++;tailDepth=Math.max(tailDepth,ranks[R]-1);}
  let cap=0,longest=0;
  for(let r=0;r<=H/2;r++){
    let d=Infinity;
    for(let a=0;a<=bound;a+=H){
      if(ranks[a+r]){d=a+r;break;}
      if(ranks[a+H-r]){d=a+H-r;break;}
    }
    assert(d<=bound);cap=Math.max(cap,d);longest=Math.max(longest,ranks[d]-1);
  }
  assert.equal(R,reference.R);assert.equal(cap,reference.cap);
  assert.equal(longest,reference.longest);
  return {R,cap,tailDepth,longest};
}
function descending(m,b,t,A,B,C,limit){
  let todo=[0],trace=[],certified=0;
  for(let n=1;n<=limit&&todo.length;n++){
    const H=3**n;
    let pending=todo.flatMap(z=>[z,z+H/3,z+2*H/3]);
    const F=new Int32Array(H),E=new Int32Array(H),from=new Int32Array(H);
    const tag=new Uint8Array(H);
    for(let q=0,mult=1;mult<H&&pending.length;q++,mult*=m){
      let cnt=0,maxF=0,maxE=0;
      supports(m,b,n,q,(ee,ff)=>{
        maxF=Math.max(maxF,ff[ff.length-1]);maxE=Math.max(maxE,ee);
        for(let j=0;j<ff.length;j++){
          const r=ff[j]%H;
          assert(tag[r]!==q+1);
          F[r]=ff[j];E[r]=ee;tag[r]=q+1;from[cnt++]=r;
        }
      });
      assert(2*mult*H<2**53);
      assert(2*A*C*(H+mult)+B*(C*t*maxE+maxF)<2**53);
      const left=-2*C*A*(H-mult),right=2*C*A*(H+mult);
      const rem=[];
      for(const z of pending){
        const target=(2*mult*z)%H;
        let hit=false;
        for(let j=0;j<cnt;j++){
          const v=from[j];
          let u=v+target;if(u>=H)u-=H;
          if(tag[u]!==q+1)continue;
          const base=B*C*t*(E[u]-E[v]);
          const corr=B*Math.abs(F[u]-F[v]);
          if(base-corr>left && base+corr<right){
            assert.equal((F[u]-F[v]-2*mult*z)%H===0,true);
            assert((F[u]-F[v])%2===0&&(E[u]-E[v])%2===0);
            hit=true;certified++;break;
          }
        }
        if(!hit)rem.push(z);
      }
      pending=rem;
    }
    todo=pending;trace.push(todo.length);
  }
  assert.equal(todo.length,0);
  return {m,b,t,trace,certified};
}
if(process.argv.includes("--delta")){
  for(const m of [4,5])for(let delta=1;delta<=6;delta++){
     let x=descending(m,1,3**delta,6-m,9-m,10,14);
     assert.equal(x.trace.length,(m===4?[3,6,8,9,11,12]:[7,8,9,11,12,14])[delta-1]);
     console.log(JSON.stringify(x));
   }
}else{
  const local=path.join(__dirname,"families.jsonl");
  const list=fs.readFileSync(local,"utf8").replace(/^\uFEFF/,"").trim().split(/\r?\n/).map(x=>JSON.parse(x));
  assert.equal(list.length,27);
  const expected=[];
  function add(m,bs,ts,B,C,beta){for(const b of bs)for(const t of ts)expected.push([m,b,t,B,C,beta].join('/'));}
  add(4,[1],[1,5,7],5,100,2);
  add(4,[3,5],[1,5,7],100,500,2);
  add(5,[1],[1,2,4],5,40,3);
  add(5,[2,3,4],[1,2,4,7,8],5,40,3);
  assert.deepEqual(list.map(({m,b,t,B,C,beta})=>[m,b,t,B,C,beta].join('/')).sort(),expected.sort());
  let depth=0,covers=0;
  for(const {m,b,t,B,C,beta,trace,blocks} of list){
    const from=descending(m,b,t,1,B,C,11);assert.deepEqual(from.trace,trace);covers+=from.certified;
    if(trace.length>10)assert(3**10<C*m**4);
    let last;
    for(const n of [8,9,10]){
      const val=correction(m,b,t,n,blocks[n-8]);
      assert(val.cap<=beta*(3**n-m**4));
      depth=Math.max(depth,val.longest);
      if(n===10){
        assert((val.R+1-beta*m**4)*C*B>=(B+C)*3**n);
        depth=Math.max(depth,val.tailDepth);last=val.tailDepth;
      }
    }
    console.log(JSON.stringify({m,b,t,tailDepth:last,maximum:depth}));
  }
  assert.equal(covers,6691);assert.equal(depth,7);
  console.log(JSON.stringify({tables:list.length,blocks:list.length*3,depth,covers}));
}
