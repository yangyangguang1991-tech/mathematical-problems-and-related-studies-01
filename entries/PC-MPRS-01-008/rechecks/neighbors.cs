using System;
using System.Collections.Generic;
using System.Threading.Tasks;

// Segmented sieve for p separately for each small a. No shared prime bitset.
// For each even term, inspect its two odd neighbors, including at block edges.
public static class Neighbors {
    const int L=1<<25;
    const long X=1L<<37, Scale=100000000000000000L;
    static readonly bool[] small=new bool[(1<<23)+1];
    static readonly List<int> primes=new List<int>();
    sealed class Scratch {
        public byte[] hit=new byte[L+2];
        public bool[] marked=new bool[(L>>3)+3];
    }
    static void Insert(byte[] hits,long i){
        if(hits[i]!=0) throw new Exception("Duplicate representation");
        hits[i]=1;
    }
    static void Sweep(long start, Scratch buf) {
        long hi=start+L, lo=Math.Max(1L,start-1);
        Array.Clear(buf.hit,0,buf.hit.Length);
        for(long a=2;2*a*a<=hi;a++){
            long square=a*a;
            long u=Math.Max(2,(lo-1)/square+1),v=hi/square;
            if(u>v)continue;
            if(a>=128){
                for(long p=u;p<=v;p++)
                    if(!small[p]) Insert(buf.hit,p*square-start+1);
                continue;
            }
            if(u==2) Insert(buf.hit,2*square-start+1);
            long first=u|1L;
            int n=(int)((v+2-first)/2);
            if(n==0)continue;
            Array.Clear(buf.marked,0,n);
            foreach(int p in primes){
                if((long)p*p>v)break;
                long t=Math.Max((long)p*p,(first+p-1)/p*p);
                if(t%2==0)t+=p;
                for(int j=(int)((t-first)/2);j<n;j+=p) buf.marked[j]=true;
            }
            long x=first*square-start+1;
            for(int j=0;j<n;j++,x+=2*square)if(!buf.marked[j]) Insert(buf.hit,x);
        }
    }
    public static void Compare() {
        small[0]=small[1]=true;
        for(int j=2;j<small.Length;j++){
            if(small[j])continue;
            if(j>2 && (long)j*j<=X/4)primes.Add(j);
            for(long k=(long)j*j;k<small.Length;k+=j) small[k]=true;
        }
        int n=(int)(X/L);
        long[] count=new long[n],sum=new long[n];
        Parallel.For<Scratch>(0,n,new ParallelOptions{ MaxDegreeOfParallelism=8 },
            ()=>new Scratch(),(block,state,buf)=>{
            long start=(long)L*block;
            Sweep(start,buf);
            long c=0,b=0;
            for(int j=1;j<=L;j+=2)if(buf.hit[j]==1) {
                long even=start+j-1;
                if(buf.hit[j-1]==1){ c++; b=checked(b+Scale/(even-1)+Scale/even); }
                if(buf.hit[j+1]==1){ c++; b=checked(b+Scale/(even+1)+Scale/even); }
            }
            count[block]=c;
            sum[block]=b;
            return buf;
        },buf=>{});
        // The even endpoint X is a square-prime precisely when 37 is odd.
        // Test its left neighbor separately in the final small interval.
        long z=X-1;
        bool left=false;
        for(long a=2;2*a*a<=z;a++)if(z%(a*a)==0){
            long p=z/(a*a);
            bool pr=true;
            for(long i=2;i*i<=p;i++)if(p%i==0){pr=false;break;}
            if(pr)left=true;
        }
        long cnt=left?1:0, result=left?Scale/X+Scale/z:0;
        for(int t=0;t<n;t++){ cnt+=count[t]; result=checked(result+sum[t]); }
        Console.WriteLine("Last left pair " + left);
        Console.WriteLine("Pairs " + cnt + " scaled sum " + result);
        if(cnt!=124715748 || result!=51576152487657817L) throw new Exception("Mismatch");
    }
}