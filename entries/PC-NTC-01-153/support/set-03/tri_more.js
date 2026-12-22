'use strict';
// Verify the large and small parameter ranges for repeated ternary corrections.
const assert = require('node:assert/strict');
const heights = process.argv.includes('--six') ? [6] : [2,3,4,5];
function verifyLarge(m,h) {
  const T=3**h, A=6-m, B=9-m, Q=10;
  const limit=h+8;
  assert(limit<=14 && Q*m**4<=9**4);
  let pending=[0], trace=[];
  for(let n=1; n<=limit && pending.length; n++) {
    const N=3**n;
    let classes=[];
    for(const x of pending) classes.push(x,x+N/3,x+2*N/3);
    const U=new Int32Array(N), V=new Int32Array(N);
    const J=new Int32Array(N), E=new Int32Array(N);
    const cnt=new Int8Array(N).fill(-1);
    for(let q=0; m**q<N && classes.length; q++) {
      const M=m**q;
      const L=-A*(N-M), H=A*(N+M);
      const max=2*3**(n-q)*(M-3**q)/(m-3);
      assert(max<2**31 && N*M<2**53);
      assert(Q*(H+B*T*max)+B*max<2**53);
      let count=0;
      // d weights nonzero letters by 1 or 2, e weights both by 1.
      function walk(t,l,d,e,P) {
        if(t===n) {
          const i=d%N;
          assert(cnt[i]!==q && d<2**31 && e<2**31);
          U[i]=J[count]=d;
          V[i]=E[count]=e;
          cnt[i]=q;
          ++count;
          return;
        }
        if(l<n-t) walk(t+1,l,d,e,P*3);
        if(l>0) {
          walk(t+1,l-1,m*d+P,m*e+P,P*3);
          walk(t+1,l-1,m*d+2*P,m*e+P,P*3);
        }
      }
      walk(0,q,0,0,1);
      const next=[];
      for(const z of classes) {
        const r=(M*z)%N;
        let ok=false;
        for(let j=0; j<count; j++) {
          const i=(J[j]+N-r)%N;
          if(cnt[i]!==q) continue;
          const p=T*(E[j]-V[i])*B/2;
          if(p<=L || p>=H) continue;
          const v=Math.abs(J[j]-U[i])*B;
          if(v>=Q*(p-L) || v>=Q*(H-p)) continue;
          ok=true;
          break;
        }
        if(!ok) next.push(z);
      }
      classes=next;
    }
    pending=classes;
    trace.push(pending.length);
  }
  console.log(m,h,trace.join(','));
  assert.equal(pending.length,0);
}

function verifySmall(m,k,h,sigma) {
  const N=9**k, K=m**k, T=3**h;
  const B=Math.floor((T*N+2*K)/(9-m)), C=N-1-3*(N-K)/(9-m);
  const seen=new Uint8Array(2*B+1), queue=new Int32Array(2*B+1);
  const delta=[0];
  for(const [d,e] of [[1,0],[3,0],[1,1],[2,1],[4,1],[5,1]]) {
    const x=K*d+sigma*T*N*e;
    delta.push(x,-x);
  }
  let head=0,tail=0,need=B+1;
  function add(x) {
    if(Number.isInteger(x) && x<seen.length && !seen[x]) {
      seen[x]=1;
      queue[tail++]=x;
      if(x<=B) --need;
    }
  }
  for(let i=0; i<=C; i++) add(i);
  while(head<tail && need>0) {
    const y=queue[head++];
    add(3*y);
    for(const d of [-K,0,K]) add(Math.abs((3*y+d)/m));
    for(const z of delta) add(Math.abs((9*y+z)/m));
  }
  assert.equal(need,0);
  return B+1;
}
let small=0;
for(const m of [4,5]) for(const h of heights) {
  verifyLarge(m,h);
  for(const sigma of [1,-1]) for(let k=1; k<=3; k++)
    small+=verifySmall(m,k,h,sigma);
}
console.log('Small parameter starting states checked:',small);
