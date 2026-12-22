"use strict";
const V=[[511,0],[472,196],[362,362],[196,472],[0,511],[-196,472],[-362,362],[-472,196],[-511,0],[-472,-196],[-362,-362],[-196,-472],[0,-511],[196,-472],[362,-362],[472,-196]].map(v=>v.map(BigInt));
const D=1000n,E=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
function fail(s){throw Error(s)}
for(let k=0;k<16;k++){let [x,y]=V[k],[u,v]=V[(k+1)%16];let cross=x*v-y*u;if(cross<=0n||4n*cross*cross<=D*D*((u-x)**2n+(v-y)**2n))fail('inradius');for(let [a,b] of V)if((u-x)*(b-y)-(v-y)*(a-x)<0n)fail('convexity');}
function connected(mask){let reach=1;for(let j=0;j<4;j++)for(let i=0;i<6;i++)if(!(mask&(1<<i))){let [x,y]=E[i],m=(1<<x)|(1<<y);if(reach&m)reach|=m;}return reach===15?1n:0n}
let tab=Array.from({length:64},(_,k)=>[connected(k),0n]);let minimum=null,at=null,count=0;
function visit(k,word,A){let start=k===1||k===2?word[k-1]:0;
if(k===5){let [a,b]=A[0],[c,d]=A[1];let X=D*a,U=c-a,W=b-d;for(let j=start;j<16;j++){let [x,y]=V[j],C=X+x*U+y*W;count++;if(minimum===null||C<minimum){minimum=C;at=[...word,j]}}return}
for(let j=start;j<16;j++){let B=[],[x,y]=V[j];for(let h=0;h<A.length;h+=2){let [a,b]=A[h],[c,d]=A[h+1],U=c-a,W=d-b;B.push([D*a+x*U-y*W,D*b+x*W+y*U]);}visit(k+1,[...word,j],B)}}
visit(0,[],tab);
if(count!==3342336||minimum<=0n)fail('certificate');
const result={cases:count,vertices:V.map(v=>v.map(Number)),denominator:(D**6n).toString(),min_numerator:minimum.toString(),attained_at:at};
console.log(JSON.stringify(result,null,2));