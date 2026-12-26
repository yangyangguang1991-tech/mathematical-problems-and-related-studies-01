"use strict";
// Short rounds and both signs at each rational endpoint.
// Work in doubled coordinates F = sum of (3b-1 or 3b+1) times place weights.
// No half-integer alphabet or subtraction of a parity correction is required.
const assert=require("node:assert/strict");


function supports(m,b,n,q,emit){
  const N=2**n,R=2**q;
  for(let mask=0;mask<N;mask++){
    let bits=0;
    for(let i=mask;i;i&=i-1)bits++;
    if(bits!==q)continue;
    const w=[];
    for(let i=0;i<n;i++)if((mask>>i)&1)w.push(3**i*m**(q-w.length-1));
    const E=w.reduce((x,y)=>x+y,0);
    const F=new Float64Array(R);
    const bound=(3*b+1)*E;assert(bound<2**53);
    F[0]=(3*b-1)*E;
    for(let a=0;a<q;a++)for(let j=0;j<2**a;j++)F[j+2**a]=F[j]+2*w[a];
    assert.equal(F[R-1],bound);
    emit(E,F);
  }
}
function descending(m,s,A,beta,r,limit=12){
  const b=1,C=1000,margin=A*r-1000*beta;assert(margin>0);let todo=[0],trace=[],certified=0;
  for(let n=1;n<=limit&&todo.length;n++){
    const H=3**n;
    let pending=todo.flatMap(z=>[z,z+H/3,z+2*H/3]);
    const F=new Float64Array(H),E=new Float64Array(H),from=new Int32Array(H);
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
      assert(2*(H+mult)*margin+1000*r*maxE+1000000*maxF<2**53);
      
      const rem=[];
      for(const z of pending){
        const target=(2*mult*z)%H;
        let hit=false;
        for(let j=0;j<cnt;j++){
          const v=from[j];
          let u=v+target;if(u>=H)u-=H;
          if(tag[u]!==q+1)continue;
          const ep=s*(E[u]-E[v]),dp=F[u]-F[v];
          const lo=2*(mult-H),hi=2*(H+mult),cost=1000000*dp+1000*r*ep;
          if(1000*ep>=lo*A && 1000*ep<=hi*A && cost>=lo*margin && cost<=hi*margin){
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
    if(n>=12) assert(todo.length===0||limit>12);
  }
  assert.equal(todo.length,0);
  return {s,trace,certified};
}

function verifyCover(m,n,q,D,center=0){
  const groups=[],H=3**n;
  supports(m,1,n,q,(ee,F)=>groups.push({ee,F}));
  let bound=Math.max(...groups.map(u=>u.F.at(-1)))/2;
  const step=new Uint8Array(bound+1);
  step[0]=1;
  for(let i=1;i<=4;i++){
    for(let x of groups)for(let y of groups){
      if(y.ee>x.ee||step[(x.ee-y.ee)/2]!==i)continue;
      for(let a=0;a<x.F.length;a++)for(let b=0;b<y.F.length;b++){
        const d=Math.abs(x.F[a]-y.F[b])/2;
        if(!step[d])step[d]=i+1;
      }
    }
  }
  let R=0,max=0,needed=0;
  while(step[R+1])R++;
  for(let u=1;u<H/2;u++){
    let d;
    for(let j=0;j<=D;j+=H){
      if(step[j+u]){ d=j+u;break; }
      if(step[j+H-u]){ d=j+H-u;break; }
    }
    assert(d<=D);max=Math.max(max,d);needed=Math.max(needed,step[d]-1);
  }
  assert(R>=center);
  console.log(JSON.stringify({m,n,q,D,max,needed,R}));
}
// Produce branch constants with no alphabet formulas, enumerating actual inputs.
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
  const {H,M,delta}=shifts(m,j===1?4:2,j===1?2:1,a);
  assert.equal(new Set(delta.map(x=>(x%H+H)%H)).size,H);
  const A=Math.max(...delta.map(Math.abs)),B=j===1?Math.floor(A/(H-M)):Math.floor((Q+5*K)/(9-m));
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
  if(j===1) console.log(JSON.stringify({m,j,k,s,a,A,B,shifts:delta.length}));
  return B+1;
}
for(const m of [4,5]){
  const a=m===4?657:638;
  for(let q=1;q<=5;q++) verifyCover(m,2*q,q,(9**q-1)/2,2*9**q/3-1);
  const rows=m===4?[[0,0,0,1000,1600],[9,8,29180,746,1500],[10,9,112915,656,1140],[11,10,431977,581,910]]:[[0,0,0,500,1000],[9,7,16111,333,800],[10,8,58708,333,800],[11,9,254174,176,500]];
  let count=0,cases=0;
  for(let j=1;j<=11;j++)for(let k=1;k<=j;k++)if(j<=2*k&&1000*3**j>=(m===4?910:500)*m**k){
    for(let s of [-1,1]){count+=checkSmall(m,k,j,s);cases++;}
  }
  console.log(JSON.stringify({m,cases,count}));
  for(const [n,q,D,b,r] of rows){
    if(n)verifyCover(m,n,q,D);
    console.log(JSON.stringify({m,n,q,D,b,r,checks:[1,-1].map(s=>descending(m,s,a,b,r,n===11?14:12))}));
  }
}


