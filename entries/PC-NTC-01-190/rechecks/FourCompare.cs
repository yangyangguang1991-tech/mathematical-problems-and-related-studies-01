using System;
using System.Collections.Generic;
using System.Numerics;
using System.Linq;

public static class FourCompare {
    static readonly List<int> primes=new List<int>();
    static readonly HashSet<long> seen=new HashSet<long>();
    static readonly HashSet<string> leaves=new HashSet<string>();
    static long[] primes4=new long[4];
    static int[] powers4=new int[4];
    static readonly Dictionary<int,int[]> lists=new Dictionary<int,int[]>();
    static int pairs, tries, last, roots;
    static long largest;
    static FourCompare(){
        bool[] used=new bool[2200001];
        for(int i=2;i<used.Length;i++)if(!used[i]){
            primes.Add(i);
            if(i<1500)for(int j=i*i;j<used.Length;j+=i)used[j]=true;
        }
    }
    static bool test(long s,long p,int e){
        if(p==2 && (s&1)!=0)return false;
        long a=p==2?s*s/4-1:s*s-4;
        int i=0;
        while(a%p==0 && i<e){a/=p;i++;}
        if(i==e)return true;
        if((i&1)!=0)return false;
        if(p==2)return a%(1<<Math.Min(3,e-i))==1;
        if(p>3000000000L)return BigInteger.ModPow(a,(p-1)/2,p)==1;
        long v=1;
        a%=p;
        for(long j=p/2;j!=0;j>>=1){
            if((j&1)==1)v=v*a%p;
            a=a*a%p;
        }
        return v==1;
    }
    static int[] list(int i,int j){
        int k=100*i+j;
        if(!lists.ContainsKey(k)){
            var vals=new List<int>();
            for(int s=3;s<65536;s++)
                if((i==0||test(s,2,i))&&(j==0||test(s,3,j)))vals.Add(s);
            lists[k]=vals.ToArray();
        }
        return lists[k];
    }
    static bool check(long s,long n){
        for(int i=3;i>=0;i--)
            if(primes4[i]>3&&!test(s,primes4[i],powers4[i]))return false;
        for(long x=1;2*x<=s&&s*s>=4*n+4;x++)
            if((x*(s-x)-1)%n==0)return false;
        return true;
    }
    static void candidate(long n){
        tries++;
        if(!seen.Add(n))return;
        largest=Math.Max(largest,n);
        int i=0,j=0;
        for(int k=0;k<4;k++){
            if(primes4[k]==2)i=powers4[k];
            if(primes4[k]==3)j=powers4[k];
        }
        foreach(int s in list(i,j))if(check(s,n))return;
        if(n>1260){
            for(int s=65536;s<=2192830;s++)
                if((i==0||test(s,2,i))&&(j==0||test(s,3,j))&&check(s,n))return;
            throw new Exception("Unresolved candidate "+n);
        }
        HashSet<long> A=new HashSet<long>(),B=new HashSet<long>();
        for(long x=1;x<n;x++)for(long y=x;y<n;y++)if(x*y%n==1){
            A.Add(x+y); B.Add((x+y)%n);
        }
        if(A.Count==2*B.Count){
            if(n!=1260 || A.Count!=48 || B.Count!=24)
                throw new Exception("Unexpected equality or cardinalities");
            Console.WriteLine("Equality "+n+" "+A.Count+" "+B.Count);
            roots++;
        }
    }
    static long[] divs=new long[16];
    static int[] exps=new int[16];
    static int nf;
    static void select(int pos,int index,long n,bool repeat){
        if(pos==4){
            if(repeat)candidate(n);
            return;
        }
        for(int j=index;j<nf && nf-j>=4-pos;j++){
            long v=n;
            primes4[pos]=divs[j];
            for(int e=1;e<=exps[j];e++){
                powers4[pos]=e;
                v*=divs[j];
                select(pos+1,j+1,v,repeat||e>=2);
            }
        }
    }
    static void divisors(long n,int h,int[] fixedPrimes){
        pairs++;
        int offset=0;
        if(h>0){
            int z=0;
            while(n%2==0){n/=2;z++;}
            primes4[0]=2;powers4[0]=z;offset++;
        }else while(n%2==0)n/=2;
        foreach(int p in fixedPrimes){
            int z=0;
            while(n%p==0){n/=p;z++;}
            primes4[offset]=p;powers4[offset]=z;offset++;
        }
        nf=0;
        foreach(long p in primes){
            if(p*p>n)break;
            if(n%p!=0)continue;
            int z=0;
            while(n%p==0){n/=p;z++;}
            divs[nf]=p;exps[nf]=z;nf++;
        }
        if(n>1){divs[nf]=n;exps[nf++]=1;}
        if(nf+offset<4)return;
        int[] max=(int[])powers4.Clone();
        void fixedExp(int i,long v,bool rep){
            if(i==offset){select(i,0,v,rep);return;}
            bool two=primes4[i]==2;
            int start=two?h:2,end=two&&h<7?Math.Min(max[i],h+1):max[i];
            for(int e=1;e<=end;e++){
                v*=primes4[i];
                powers4[i]=e;
                if(e>=start)fixedExp(i+1,v,rep||e>1);
            }
        }
        fixedExp(0,1,false);
    }
    static void scan(int h,int[] P,long s){
        long d=1L<<h;
        foreach(long p in P){
            if(d>(s*s/4-1)/(p*p))return;
            d*=p*p;
        }
        for(long x=1;x<=s/2;x++){
            long v=x*(s-x)-1;
            if(v%d==0)divisors(v,h,P);
        }
    }
    public static void Step(int h,int[] P,int[] sums){
        foreach(long s in sums){
            scan(h,P,s);
            if(P.Length+(h==0?0:1)!=3)continue;
            long t=s*s-4;
            while(t%2==0)t/=2;
            var extra=new List<int>();
            foreach(int p in primes){
                if((long)p*p>t)break;
                if(t%p!=0)continue;
                bool odd=false;
                while(t%p==0){t/=p;odd=!odd;}
                if(odd)extra.Add(p);
            }
            if(t>1)extra.Add(checked((int)t));
            foreach(int p in extra){
                var L=P.Append(p).OrderBy(x=>x).ToArray();
                if(!leaves.Add(h+":"+String.Join(",",L)))continue;
                for(int b=3;b<=2192830;b++){
                    if(h>0&&!test(b,2,h<7?h+1:90))continue;
                    if(!L.All(x=>test(b,x,90)))continue;
                    scan(h,L,b);last++;break;
                }
            }
        }
    }
    public static void Finish(){
        Console.WriteLine("Terminals "+last+" positions "+pairs+" trials "+tries);
        Console.WriteLine("Distinct "+seen.Count+" maximum "+largest);
        if(last!=2656||pairs!=3858105||tries!=18988707||seen.Count!=6994301||
          largest!=1202125851648L||roots!=1||!seen.Contains(1260))throw new Exception("Mismatch");
    }
}
