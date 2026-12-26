"use strict";
// Independent tighter bounds for lifts.json, including the exceptional tree.
// The six basic block bounds and the excluded classes at n=16 are checked
// in the base scan and the block program.
const assert=require("node:assert/strict");
const cert=require("./lifts.json");
const exceptions=[10693978,10694234,19710655,19710911,19905622,19905878,20184235,20184491,20188123,20188267,20188379,20188523,20189419,20189675,20189851,20190107,20193955,20194211,20195491,20195747,20199787,20200043,20200867,20201123,20201323,20201515,20201579,20201771,21015079,21015335,21078259,21078515,21084199,21084455,21104827,21105083,21127831,21128087,21129127,21129383,21155047,21155303];
assert.equal(exceptions.length,42);
assert.equal(new Set(exceptions).size,42);
const B=3**16;
assert(exceptions.every(x=>0<x&&2*x<B));
assert(67834631<=3*(B-4**5));
const mod=(d,H)=>((d%H)+H)%H;
const values={};
let total=0;
for(let n=17;n<=21;n++){
  const H=3**n,q=n===21?6:5,M=4**q;
  const words=new Set(),index=new Map();
  for(const row of Object.values(cert[n]))for(const [x,y] of row){words.add(x);words.add(y);}
  // Build E directly by summing weights over the position set. Retain only
  // requested D, without decoding D modulo three.
  assert(2*3**(n-q)*(M-3**q)<10**11);
  let count=0;
  for(let mask=1;mask<2**n;mask++){
    let r=0;
    for(let x=mask;x;x&=x-1)r++;
    if(r!==q)continue;
    const w=[];
    for(let k=0;k<n;k++) if(mask&(1<<k))w.push(3**k*4**(q-w.length-1));
    const E=w.reduce((a,b)=>a+b,0);
    const D=new Float64Array(2**q); D[0]=E;
    for(let k=0;k<q;k++)for(let i=0;i<2**k;i++)D[i+2**k]=D[i]+w[k];
    for(const d of D)if(words.has(d)){assert(!index.has(d));index.set(d,E);}
    count+=D.length;
  }
  assert.equal(words.size,index.size);
  const tail=q===5?15:17;
  const radius=q===5?3**15-7299794-1:Math.floor((2*3**17+3*4**6)/5)-1;
  const known=x=>{
    for(let a=0;a<=n-tail;a++)if(x%3**a===0&&x<=radius*3**a)return true;
    return false;
  };
  let cap=0,longest=0;
  const ok=values[n]=new Map();
  for(const [key,chain] of Object.entries(cert[n])){
    const t=Number(key);assert(Number.isSafeInteger(t)&&t>=0&&t<H);
    let x=t,d=t;
    for(let l=0;l<chain.length;l++){
      const [u,v]=chain[l];
      if(l===0){d=u-v;assert.equal(mod(d,H),t);}
      else assert.equal(u-v,x);
      x=Math.abs(index.get(u)-index.get(v))/2;
      assert(Number.isSafeInteger(x));
    }
    assert(known(x));
    assert(Math.abs(d)<=3*(H-M));
    ok.set(t,d);ok.set(mod(-t,H),-d);
    cap=Math.max(cap,Math.abs(d));longest=Math.max(longest,chain.length);total++;
  }
  assert.equal(cap,[321522794,324179813,840740465,2390422421,7237166750][n-17]);
  console.log(JSON.stringify({n,q,count,certificates:ok.size/2,cap,longest}));
}
assert.equal(total,174);
// Inspect every fine class on both sides; no dependence on the original lift loop.
const levels=[0,0,0,0,0];
for(const g of exceptions)for(const sign of [-1,1])for(let top=0;top<3**5;top++){
  const z=mod(sign*g+top*B,3**21);
  let done=false;
  for(let n=17;n<=21;n++){
    const target=mod(z*(n===21?4:1),3**n);
    if(values[n].has(target)){levels[n-17]++;done=true;break;}
  }
  assert(done);
}
assert.deepEqual(levels,[19440,648,216,72,36]);
console.log(JSON.stringify({fineClasses:levels.reduce((a,b)=>a+b,0),levels}));
const blocks={a:[2,1,4],b:[5,2,122],c:[8,3,3280],d:[14,5,2391484],e:[15,5,7299794],f:[11,4,88573]};
for(const [n,q,D] of Object.values(blocks))assert(D<=3*(3**n-4**q));
for(const [i,row] of ["e","d","bc","abb","aaab","ac"].entries()){
  let H=1,M=1,D=0;
  for(const item of row){
    const [n,q,x]=blocks[item];
    D=4**q*D+H*x; H*=3**n; M*=4**q;
  }
  assert(H===3**(15-i)&&M===4**(i===5?4:5));
  assert.equal(D,[7299794,2391484,804848,285406,97450,29776][i]);
  assert(1000*(D+3*M)<568*H);
  console.log(JSON.stringify({row,H,M,D}));
}
// Final tail is either (15,5) or (31,10).
for(const [n,q] of [[15,5],[31,10]]){
  const H=3n**BigInt(n),M=4n**BigInt(q);
  assert(568n*H+3000n*M<570n*H);
  assert(570n*H<600n*(H-M));
}
for(let r=0;r<=5;r++){
  const a=r+Number(r%5!==0),b=r+Number(r>=1&&r<=3);
  assert(a<=Math.ceil(5*(5+r)/6)-3);
  assert(a<=Math.ceil(5*(6+r)/6)-4);
  assert(b<=Math.ceil(5*(6+r)/6)-4);
}
for(const m of [4,5])for(let h=7;h<=10;h++){
  const k=Math.ceil(5*h/6)-3;
  if(h===7){
    assert.equal(k,3);
    assert(2*k+2===8&&10*m**k<=3**8);
  }else{
    assert(k>=4&&k>=h-5);
    assert(10*m**k<=3**(2*k+h-6));
  }
  console.log(JSON.stringify({m,h,k,base:h===7?2:h-6}));
}
assert(100*4**4<=3**(2*4+2));
assert(10*5**4<=3**(2*4+3));
console.log("Tight block bounds and residue reductions passed.");

test(4,16,5,67834631,4,true);
{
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


const check7=descending(4,1,2187,2,5,100,13);
assert.deepEqual(check7.trace,[2,4,8,16,48,128,320,750,1706,2682,975,48,0]);
assert.equal(check7.certified,13377);
console.log(JSON.stringify(check7));
function shifts(m,n,q,a){
  const H=3**n,M=m**q;
  let values=[],delta=new Set();
  for(let u=0;u<H;u++){
    let y=u,cnt=0;
    for(let j=0;j<n;j++){
      if(y%3!==0){
        const r=a.find(d=>(m*y+d)%3===0); assert(r!==undefined);
        y=(m*y+r)/3;cnt++;
      }else y/=3;
    }
    if(cnt===q)values.push(H*y-M*u);
  }
  for(let x of values)for(let y of values)delta.add((x-y)/2);
  for(let d of delta)assert(Number.isInteger(d));
  return {H,M,delta:Array.from(delta)};
}
function checkSmall(m,k,j,s){
  const Q=3**j,K=m**k,a=[Q+2*s*K,Q+4*s*K];
  const {H,M,delta}=shifts(m,2,1,a);
  assert.equal(new Set(delta.map(x=>(x%H+H)%H)).size,H);
  const A=Math.max(...delta.map(Math.abs)),B=Math.floor((Q+5*K)/(9-m));
  assert((B+1)*(H-M)>A);
  const steps=[[1,0],[1,1],[2,1]].map(([u,v])=>shifts(m,u,v,a));
  const reach=new Uint8Array(4*B+1),Q0=new Int32Array(4*B+1);
  Q0[0]=0;reach[2*B]=1;let p=0,top=1,todo=2*B;
  while(p<top&&todo){
    const y=Q0[p++];
    for(let row of steps)for(let d of row.delta){
      const x=(row.H*y+d)/row.M;
      if(!Number.isInteger(x)||Math.abs(x)>2*B||reach[x+2*B])continue;
      Q0[top++]=x;reach[x+2*B]=1;
      if(Math.abs(x)<=B)todo--;
    }
  }
  assert.equal(todo,0);
  console.log(JSON.stringify({m,j,k,s,a,A,B,shifts:delta.length}));
  return B+1;
}

for(const m of [4,5]){
  for(let k=1;k<=3;k++)for(let h=0;h<=6;h++)for(const s of [1,-1])checkSmall(m,k,2*k+h,s);
  for(const [k,h] of [[2,7],[3,8]])for(const s of [1,-1])checkSmall(m,k,2*k+h,s);
}

}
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
          missing++;if(samples.length<90)samples.push(d);continue;
        }
      }
      ranks[lev[rep]-1]++;
      if(cap<rep)cap=rep;
    }
    steps.push({r,pairs,missing,cap,ranks,samples});
    console.log(JSON.stringify({m,n,q,A,count,...steps[steps.length-1]}));
    assert.equal(missing,[21436216,8934782,1253,42][r-1]);
    if(r===4){assert.equal(missing,42);assert.deepEqual(samples,exceptions);assert.equal(cap,67834631);
      if(!extended)assert((9-m)*cap<=3*(H-M));
      return;
    }
    assert(pairs>0);
  }
  throw Error("coverage failure");
}
