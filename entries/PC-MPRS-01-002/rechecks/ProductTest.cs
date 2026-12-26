// Radicals for odd pairs. All integral arithmetic is checked by the compiler switch.
// Each half of the residue list is merged in sorted order, without binary searches.
using System;
using System.Collections.Generic;
using U = System.UInt128;
using Z = System.Numerics.BigInteger;

public sealed class ProductTest {
    readonly List<int> primes = new List<int>();
    readonly int[] factors = new int[48];
    readonly U[] l = new U[1<<17], r = new U[1<<17], scratch = new U[1<<17];
    readonly SortedSet<U> unresolved = new SortedSet<U>();
    readonly Z x, cap;
    readonly U bound, gap;
    long nodes, queries, trials;

    ProductTest(int digits, int distance) {
        if ((distance != 2 && distance != 4) || digits < 20 || digits > 25)
            throw new ArgumentOutOfRangeException();
        x = Z.Pow(10, digits);
        cap = x*(x+distance);
        bound = (U)x;
        gap = (U)distance;
        // Access past the table throws, so no truncation is possible.
        bool[] hit = new bool[300001];
        for (int p=3;p<hit.Length;p+=2) if (!hit[p]) {
            primes.Add(p);
            if (p<=547) for(int i=p*p;i<hit.Length;i+=2*p) hit[i]=true;
        }
    }

    static long Inverse(long a, long p) {
        long u=p, v=a, i=0, j=1;
        while (v!=0) {
            long q=u/v;
            (u,v)=(v,u-q*v);
            (i,j)=(j,i-q*j);
        }
        if (u!=1) throw new ArithmeticException();
        return (i%p+p)%p;
    }

    // A prime may divide a or a+gap. The latter choice adds one idempotent
    // times -gap. Rotate the translated list at n-w, then merge the two lists.
    int Sums(int lo, int hi, U n, U[] output) {
        if (hi-lo>17) throw new OverflowException();
        U[] a=output, b=scratch;
        a[0]=0;
        int len=1;
        for (int t=lo;t<hi;t++) {
            int p=factors[t];
            U q=n/(uint)p;
            U w=q*(U)((p-(long)gap%p)*Inverse((long)(q%(uint)p),p)%p);
            U d=n-w;
            int m=0, h=len;
            while(m<h) {
                int mid=(m+h)/2;
                if (a[mid]<d) m=mid+1; else h=mid;
            }
            int j=0,k=0;
            for(int e=m;e<len;e++) {
                U v=a[e]-d;
                while(j<len && a[j]<v) b[k++]=a[j++];
                b[k++]=v;
            }
            for(int e=0;e<m;e++) {
                U v=a[e]+w;
                while(j<len && a[j]<v) b[k++]=a[j++];
                b[k++]=v;
            }
            while(j<len) b[k++]=a[j++];
            (a,b)=(b,a);
            len*=2;
        }
        if(a!=output) Array.Copy(a,output,len);
        return len;
    }

    // Partial product of exact abundancies, with an Euler bound for the residual.
    void Incorporate(U a, ref Z top, ref Z bottom) {
        foreach (int q in primes) {
            if (q>997 || a<=1) break;
            uint p=(uint)q;
            if (a<p*p) { top*=((Z)a+1);bottom*=(Z)a;return; }
            if(a%p!=0) continue;
            U t=1;
            do { t=t*p+1; a/=p; } while (a%p==0);
            top*=(Z)t;
            bottom*=(Z)(t-t/p);
        }
        for (; a>=998; a/=998) { top*=998; bottom*=997; }
    }

    void Test(U a) {
        if((a&1)==0) return;
        trials++;
        Z top=1, bottom=1;
        Incorporate(a, ref top, ref bottom);
        Incorporate(a+gap, ref top, ref bottom);
        if (top>=4*bottom) unresolved.Add(a);
    }

    void Query(U n, int count) {
        if (n<=bound) throw new InvalidOperationException("CRT requires n>X.");
        queries++;
        int L=Sums(0,count/2,n,l), R=Sums(count/2,count,n,r);
        int start=R;
        for(int i=0;i<L;i++) {
            U a=l[i];
            if(a<=bound) for(int k=0;k<R && r[k]<=bound-a;k++) Test(a+r[k]);
            U d=n-a;
            while(start>0 && r[start-1]>d) start--;
            for(int k=start;k<R && r[k]-d<=bound;k++) Test(r[k]-d);
        }
    }

    void Walk(int index, int count, Z n, Z phi) {
        nodes++;
        if (n>4*phi) { Query((U)n,count); return; }
        while(n*primes[index]<=cap) {
            int j=index;
            Z cost=n, bottom=phi;
            while(cost*primes[j]<=cap) {
                cost*=primes[j]; bottom*=primes[j]-1; j++;
            }
            if(cost<=4*bottom) return;
            if(n>(x<<Math.Max(0,count-5))) { Query((U)n,count); return; }
            int p=primes[index++];
            factors[count]=p;
            Walk(index,count+1,n*p,phi*(p-1));
        }
    }

    public static void Run(int digits, int distance) {
        var scan=new ProductTest(digits,distance);
        scan.Walk(0,0,Z.One,Z.One);
        Console.WriteLine("X={0} gap={1} nodes={2} CRT={3} tested={4}",scan.x,distance,scan.nodes,scan.queries,scan.trials);
        foreach(U a in scan.unresolved) Console.WriteLine(a);
    }
}