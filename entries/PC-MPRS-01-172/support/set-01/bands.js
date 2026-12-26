"use strict";
// Run with node bands.js. Only the drift test requires BigInt.
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
let count=0, groups=0;
for(let a=2;a<=3;++a) for(let L=3;L<=2*a*a;++L) {
  const m=L+a;
  if(gcd(L,m)!==1 || BigInt(m)**BigInt(L-1)>=BigInt(L)**BigInt(L)) continue;
  ++groups;
  const start=count;
  for(let mask=0;mask<2**(L-1);++mask) {
    const R=Array.from({length:L},(_,j)=>j? L-m*j%L-L*((mask>>(j-1))&1):0);
    if(R.slice(1).some((r,i)=>m*(i+1)+r<=1)) throw Error("inadmissible");
    let d=R.slice(1).reduce((g,t)=>gcd(g,t-R[1]),(L-1)*R[1]);
    while(gcd(d,L*m)>1) d/=gcd(d,L*m);
    const F=x=>(m*x+R[(x%L+L)%L])/L;
    const inP=t=>t!==0 && R.includes(t);
    let merged1=false;
    for(let c=d;c*(L*L-m)<=Math.max(...R.map(Math.abs))*(L+1);c+=d) {
      ++count;
      const D=[F(c),F(-c)];
      let ok=D.some(inP);
      if(c===1) {
        ok ||= R.slice(1,-1).some((r,i)=>r-R[i+2]===m);
        ok ||= D.some(t=>R.slice(1).some(r=>(t-r)%L!==0 && inP(F(t-r))));
        merged1=ok;
      } else if(c===2 && L===3 && m===5 && merged1) {
        let t=F(c);
        while(t!==0 && t%L===0) t/=L;
        ok ||= R.slice(1).some(r=>Math.abs(t-r)===L);
      }
      if(!ok) throw Error(JSON.stringify({L,m,c,R}));
    }
  }
  console.log({L,m,checks:count-start});
}
if(count!==103755 || groups!==7) throw Error("incomplete enumeration");
console.log({groups,count,ok:true});
