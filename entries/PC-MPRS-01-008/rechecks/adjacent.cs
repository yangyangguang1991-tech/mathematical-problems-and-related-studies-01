using System;
using System.Collections.Generic;
using System.Numerics;
using System.Threading.Tasks;

// Integer rounding in units of 10^-17. All displayed totals are floors summed term by term.
public static class Adjacent {
    const long U = 100000000000000000L;
    const int Block = 1 << 25;
    const int Length = 1 << 19;
    static ulong[] composite;
    static int[] divisors;
    static long ceiling;
    static readonly ParallelOptions options = new ParallelOptions { MaxDegreeOfParallelism = 8 };

    static void Sieve(int step) {
        long start = (long)step * Length;
        long lo = 2 * start + 1, hi = Math.Min(lo + 2 * Length, ceiling + 1);
        if (lo >= hi) return;
        if (step == 0) composite[0] = 1;
        foreach (long p in divisors) {
            if (p*p >= hi) break;
            long t = Math.Max(p*p, ((lo+p-1)/p)*p);
            if ((t&1) == 0) t += p;
            for (long a = t >> 1; 2*a+1 < hi; a += p)
                composite[a >> 6] |= 1UL << (int)(a&63);
        }
    }
    static void Mark(ulong[] words, long lo, long hi) {
        Array.Clear(words,0,words.Length);
        for (long a=2; 2*a*a<=hi; a++) {
            long b=a*a;
            if (2*b >= lo) {
                long d=2*b-lo;
                words[d>>6] |= 1UL << (int)(d&63);
            }
            long begin=Math.Max(3,(lo+b-1)/b), last=hi/b;
            if ((begin&1)==0) begin++;
            if (begin > last) continue;
            long i=begin>>1,j=(last-1)>>1;
            for (long w=i>>6; w<=(j>>6); w++) {
                ulong mask=~composite[w];
                if (w==(i>>6)) mask &= ulong.MaxValue << (int)(i&63);
                if (w==(j>>6)) mask &= ulong.MaxValue >> (63-(int)(j&63));
                while (mask != 0) {
                    long p=2*(64*w+BitOperations.TrailingZeroCount(mask))+1;
                    long d=b*p-lo;
                    if(d<0 || d>Block) throw new ArithmeticException();
                    words[d>>6] |= 1UL << (int)(d&63);
                    mask &= mask-1;
                }
            }
        }
    }
    public static void Run(int e) {
        if (e<25 || e>37) throw new ArgumentOutOfRangeException();
        long X=1L<<e;
        ceiling=X/4;
        composite = new ulong[(ceiling>>7)+1];
        var bucket = new List<int>();
        for (int p=3; (long)p*p<=ceiling; p+=2) {
            bool prime=true;
            foreach (int q in bucket) {
                if (q*q>p) break;
                if (p%q==0) { prime=false; break; }
            }
            if (prime) bucket.Add(p);
        }
        divisors=bucket.ToArray();
        Parallel.For(0,(int)(ceiling/(2*Length)),options,Sieve);
        Console.WriteLine("Upper endpoint for ordinary primes " + ceiling);
        int N=(int)(X/Block);
        long[] sums=new long[N],counts=new long[N], near=new long[N], nearC=new long[N];
        int chunk=(int)(ceiling/(128*N));
        Parallel.For(0,N,options,t=>{
            for(int i=t*chunk; i<(t+1)*chunk; i++){
                ulong w=~composite[i],v=(i+1==chunk*N)?0:~composite[i+1];
                ulong pairs=w&((w>>1)|(v<<63));
                while(pairs!=0){
                    long p=128L*i+2*BitOperations.TrailingZeroCount(pairs)+1;
                    near[t]=checked(near[t]+U/p+U/(p+2));
                    nearC[t]++;
                    pairs &= pairs-1;
                }
            }
        });
        long total=0, cnt=0;
        for(int t=0;t<N;t++) { total=checked(total+near[t]);cnt+=nearC[t]; }
        Console.WriteLine("Ordinary twin pairs " + cnt + " scaled sum " + total);
        Parallel.For<ulong[]>(0,N,options,()=>new ulong[Block/64+1],(t,loop,words)=>{
            long lo=(long)t*Block;
            Mark(words,lo,lo+Block);
            for(int i=0;i<Block/64;i++){
                ulong w=words[i],pairs=w&((w>>1)|(words[i+1]<<63));
                while(pairs!=0){
                    long n=lo+64L*i+BitOperations.TrailingZeroCount(pairs);
                    sums[t]=checked(sums[t]+U/n+U/(n+1));
                    counts[t]++;
                    pairs &= pairs-1;
                }
            }
            return words;
        },words=>{});
        total=cnt=0;
        for(int t=0;t<N;t++) {
            total=checked(total+sums[t]);cnt+=counts[t];
            if((t&(t+1))==0)
                Console.WriteLine("Below " + ((long)(t+1)*Block) + " pairs " + cnt + " scaled sum " + total);
        }
        if(e==37 && (cnt!=124715748 || total!=51576152487657817L)) throw new ArithmeticException();
    }
}