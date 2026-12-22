'use strict';
// Check the ternary coalescence construction with exact integers.
const assert = require("node:assert/strict");
const abs = x => x < 0n ? -x : x;
const mod = (x, n) => ((x % n) + n) % n;
function invert(x, n) {
  let [a,b,c,d] = [x,n,1n,0n];
  while (b !== 0n) {
    const q = a/b;
    [a,b,c,d] = [b,a-q*b,d,c-q*d];
  }
  assert.equal(a,1n);
  return mod(c,n);
}
function makeProof(m,k,sigma,tau) {
  const K = m**BigInt(k), N = 9n**BigInt(k);
  const a = tau*N+2n*sigma*K, b = tau*N+4n*sigma*K;
  const r = [0n];
  for (const x of [a,b]) r[Number(mod(-m*x,3n))] = x;
  assert(r[1] && r[2]);
  const C = N-1n-3n*(N-K)/(9n-m);
  const limit = (3n*N+2n*K)/(9n-m);
  assert(C*(9n-m) > N+2n*K && 9n*C > N+5n*K);
  function digit(x,v) {
    const sign = x<0n ? -1n : 1n;
    const z = mod(abs(x)*invert(v,9n),9n);
    return sign*(z>5n ? z-9n : z);
  }
  const words = [[a,0n],[b,0n],[0n,a],[0n,b]];
  const blocks = new Map();
  for (const u of words) for (const v of words) {
    const B = u[0]-v[0]+3n*(u[1]-v[1]);
    if (!blocks.has(B)) blocks.set(B,[u,v]);
  }
  return function proof(c) {
    assert(m===4n || c%2n===0n);
    const u=[], v=[];
    let D = c;
    if (m===4n) {
      const i = mod(c+1n,3n) === 0n ? 2n : 1n;
      const j = mod(c+i,3n);
      assert(j);
      u.push(r[Number(i)]); v.push(r[Number(j)]);
      D = m*c+v[0]-u[0];
      assert.equal(D%3n,0n);
      D /= 3n;
    }
    assert.equal(D%2n,0n);
    let X = D/2n;
    function append(d,e = [2n,4n,5n].includes(abs(d)) ? (d<0n ? -1n : 1n) : 0n) {
      const B = 2n*(K*d+sigma*tau*N*e);
      const [p,q] = blocks.get(B);
      u.push(...p); v.push(...q);
      X = m*X-B/2n;
      assert.equal(X%9n,0n);
      X /= 9n;
      return e;
    }
    while (abs(X)>(tau===1n ? C : limit)) {
      const old = abs(X);
      append(digit(m*X,K));
      assert(abs(X)<old);
    }
    if (tau===3n && abs(X)>C) {
      const sign=X<0n?-1n:1n;
      const norm=invert(K,9n)*m*sigma;
      // For the branching residue, follow both forced continuations for k-1 steps.
      const succeeds = y => {
        for (let j=0;j<k;j++) {
          const z=mod(y*norm,9n);
          if (y<=C || (z!==7n && z!==8n)) return true;
          y=(m*y+3n*N+sigma*(9n-z)*K)/9n;
        }
        return false;
      };
      let forced=false;
      while (abs(X)>C) {
        const y=sign*X;
        assert(y>C && y<=limit);
        if (y%3n===0n) {
          u.push(0n); v.push(0n); X/=3n;
          assert(abs(X)<=C);
          break;
        }
        const z=mod(y*norm,9n);
        if (z<=5n) {
          append(z*sigma*sign,sigma*sign);
          assert(abs(X)<=C);
          break;
        }
        if ((9n-m)*y===3n*N+2n*sigma*K) {
          assert(m===4n && sigma===1n);
          u.push(sign===1n? b:a); v.push(sign===1n? a:b);
          X=(m*X-sign*K)/3n;
          append(-sign,0n);
          assert(abs(X)<=C);
          break;
        }
        let e=-sigma;
        if (z===8n && !forced) {
          const y0=(m*y+sigma*K)/9n;
          if (succeeds(y0)) e=0n;
          else assert(succeeds(y0+N/3n));
          forced=true;
        }
        append(sign*sigma*(z-9n),sign*e);
      }
    }
    let y=X, E=0n;
    const second=[];
    for (let i=1; i<=k; ++i) {
      const h=m**BigInt(k-i), d=digit(y,h);
      y -= h*d;
      assert.equal(y%9n,0n);
      y /= 9n;
      const e = append(d);
      E = m*E + 9n**BigInt(i-1)*e;
      second.push(-sigma*tau*e);
    }
    assert.equal(y,0n);
    assert.equal(X,-sigma*tau*E);
    second.forEach(d=>append(d));
    assert.equal(X,0n);
    // Recover the starting residue from the first word alone.
    let A=0n, L=1n, M=1n;
    for (const p of u) {
      const t=p===0n ? 1n : m;
      A = t*A+L*p;
      L *= 3n;
      M *= t;
    }
    const x=mod(-A*invert(M,L),L);
    const run = (z,w) => {
      let count=0;
      for (const p of w) {
        assert.equal(r[Number(mod(z,3n))],p);
        if (p!==0n) ++count;
        z=(p===0n ? z : m*z+p);
        assert.equal(z%3n,0n);
        z/=3n;
      }
      return [z,count];
    };
    assert.deepEqual(run(x,u),run(x+c,v));
    return u.length;
  }
}
for (const tau of [1n,3n]) for (const m of [4n,5n]) for (const s of [1n,-1n]) {
  const step = m===4n ? 1n : 2n;
  let count=0, maxSteps=0;
  for (let k=1; k<=5; ++k) {
    const prove=makeProof(m,k,s,tau);
    const B = tau*9n**BigInt(k)+4n*m**BigInt(k);
    for (let c=0n; c<=B; c+=step) {
      maxSteps=Math.max(maxSteps,prove(c));
      ++count;
    }
  }
  for (const k of [6,7,10,20,50,100]) {
    const prove=makeProof(m,k,s,tau), K=m**BigInt(k), N=9n**BigInt(k);
    const C=N-1n-3n*(N-K)/(9n-m);
    for (const x of [K,N,C-1n,C,C+1n,10n**100n+N]) {
      for (const c of [2n*x,-2n*x,2n*x-step]) {
        maxSteps=Math.max(maxSteps,prove(c));
        ++count;
      }
    }
  }
  console.log({tau:Number(tau),m:Number(m),sigma:Number(s),count,maxSteps});
}
