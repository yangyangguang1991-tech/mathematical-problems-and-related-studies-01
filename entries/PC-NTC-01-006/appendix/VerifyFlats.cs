// Independent verification of the smallest more-products-than-quotients set.
// PowerShell: Add-Type -Path ./VerifyFlats.cs; [VerifyFlats]::Run()
using System;
using System.Collections.Generic;
using System.Linq;

public class VerifyFlats {
    sealed class Equation {
        public int Pivot;
        public long[] Coeff;
        public Equation(int p, long[] c) { Pivot=p; Coeff=c; }
    }
    sealed class Pattern {
        public int[] Index;
        public int[] Sign;
        public Pattern(List<int> indices, List<int> signs) {
            Index=indices.ToArray(); Sign=signs.ToArray();
        }
    }
    readonly int m, d;
    readonly List<long[]> forms = new List<long[]>();
    readonly List<Pattern> patterns = new List<Pattern>();
    readonly long[] ranks, tested = new long[8], balanced = new long[8], asymmetric = new long[8];
    readonly int[] maximum = Enumerable.Repeat(-999,8).ToArray();
    long positivityTests;
    Action<int,ulong[,],ulong[,]> observer;

    VerifyFlats(int points) {
        m=points; d=m-1; ranks=new long[Math.Max(1,d)];
        // x_i+x_l=x_j+x_k, with x_i<x_j<=x_k<x_l.
        for(int i=0;i<m;i++) for(int j=i+1;j<m;j++)
            for(int k=j;k<m;k++) for(int l=k+1;l<m;l++) {
                long[] form=new long[d];
                for(int a=i;a<j;a++) form[a]=1;
                for(int a=k;a<l;a++) form[a]=-1;
                forms.Add(form);
            }
        MakePatterns(0,new List<int>(),new List<int>());
    }
    void MakePatterns(int i,List<int> idx,List<int> signs) {
        if(idx.Count+(m-i)>7) return;
        if(i==m) { patterns.Add(new Pattern(idx,signs)); return; }
        for(int flags=1;flags<=3;flags++) {
            int before=idx.Count;
            for(int s=0;s<2;s++) if((flags & (1<<s))!=0) { idx.Add(i); signs.Add(s); }
            MakePatterns(i+1,idx,signs);
            idx.RemoveRange(before,idx.Count-before); signs.RemoveRange(before,signs.Count-before);
        }
    }
    static long Gcd(long a,long b) {
        a=Math.Abs(a); b=Math.Abs(b);
        while(b!=0) { long r=a%b; a=b; b=r; }
        return a;
    }
    static int First(long[] a) { return Array.FindIndex(a,x=>x!=0); }
    static void Primitive(long[] a,bool orient) {
        long g=0;
        foreach(long x in a) g=Gcd(g,x);
        if(g==0) return;
        if(orient && a[First(a)]<0) g=-g;
        for(int i=0;i<a.Length;i++) a[i]/=g;
    }
    static string Key(long[] a) { return String.Join(",",a); }
    static long[] Combine(long u,long[] a,long v,long[] b) {
        var c=new long[a.Length];
        checked { for(int i=0;i<c.Length;i++) c[i]=u*a[i]+v*b[i]; }
        return c;
    }
    static long[] Cancel(long[] a,Equation row) {
        int p=row.Pivot;
        if(a[p]==0) return a;
        long[] b=Combine(row.Coeff[p],a,-a[p],row.Coeff);
        Primitive(b,true); return b;
    }
    static Equation[] Append(Equation[] rows,long[] residual) {
        var added=new Equation(First(residual),residual);
        var next=new List<Equation>();
        foreach(Equation row in rows) next.Add(new Equation(row.Pivot,Cancel(row.Coeff,added)));
        next.Add(added);
        return next.OrderBy(r=>r.Pivot).ToArray();
    }
    long[][] Kernel(Equation[] rows) {
        // Gap coordinates as linear forms on the free variables, all scaled
        // by the SAME positive denominator so literal equality is preserved.
        var pivots=new bool[d]; long den=1;
        foreach(Equation row in rows) {
            pivots[row.Pivot]=true;
            long z=row.Coeff[row.Pivot];
            den=checked((den/Gcd(den,z))*z);
        }
        int[] free=Enumerable.Range(0,d).Where(j=>!pivots[j]).ToArray();
        var B=new long[d][];
        for(int i=0;i<d;i++) B[i]=new long[free.Length];
        for(int j=0;j<free.Length;j++) B[free[j]][j]=den;
        foreach(Equation row in rows) for(int j=0;j<free.Length;j++)
            B[row.Pivot][j]=checked(-(den/row.Coeff[row.Pivot])*row.Coeff[free[j]]);
        return B;
    }
    static bool Positive(long[][] B) {
        // Fourier--Motzkin elimination of homogeneous STRICT inequalities.
        // For each positive/negative pair take the positive combination
        // that eliminates the coordinate. A zero row would assert 0>0.
        var sys=new List<long[]>(B);
        if(sys.Any(a=>First(a)<0)) return false;
        for(int j=(B.Length==0 ? 0 : B[0].Length)-1;j>=0;j--) {
            var pos=sys.Where(a=>a[j]>0).ToArray();
            var neg=sys.Where(a=>a[j]<0).ToArray();
            var next=sys.Where(a=>a[j]==0).ToList();
            foreach(var p in pos) foreach(var n in neg) {
                var a=Combine(-n[j],p,p[j],n);
                if(First(a)<0) return false;
                Primitive(a,false); next.Add(a);
            }
            sys=next;
        }
        return true;
    }
    static ulong Label(Dictionary<string,int> ids,long[] v) {
        int id; string key=Key(v);
        if(!ids.TryGetValue(key,out id)) { id=ids.Count; ids.Add(key,id); }
        if(id>=64) throw new Exception("A cardinality label no longer fits.");
        return 1UL<<id;
    }
    static int Count(ulong x) {
        x-=(x>>1)&0x5555555555555555UL;
        x=(x&0x3333333333333333UL)+((x>>2)&0x3333333333333333UL);
        return (int)(unchecked(((x+(x>>4))&0x0f0f0f0f0f0f0f0fUL)*0x0101010101010101UL)>>56);
    }
    void Scan(Equation[] rows,long[][] gaps) {
        var x=new long[m][];
        x[0]=new long[d-rows.Length];
        for(int i=1;i<m;i++) x[i]=Combine(1,x[i-1],1,gaps[i-1]);
        var sums=new Dictionary<string,int>(); var diffs=new Dictionary<string,int>();
        var product=new ulong[m,m]; var quotient=new ulong[m,m];
        for(int i=0;i<m;i++) for(int j=0;j<m;j++) {
            product[i,j]=Label(sums,Combine(1,x[i],1,x[j]));
            quotient[i,j]=Label(diffs,Combine(1,x[i],-1,x[j]));
        }
        if(observer!=null) observer(m,product,quotient);
        bool mirrored=true;
        for(int i=0;i<m;i++) mirrored &= product[i,m-1-i]==product[0,m-1];
        foreach(Pattern a in patterns) {
            int n=a.Index.Length; ulong pp=0,pn=0,qp=0,qn=0;
            for(int i=0;i<n;i++) for(int j=0;j<n;j++) {
                int v=a.Index[i], w=a.Index[j];
                if(a.Sign[i]==a.Sign[j]) { pp|=product[v,w]; qp|=quotient[v,w]; }
                else { pn|=product[v,w]; qn|=quotient[v,w]; }
            }
            int delta=Count(pp)+Count(pn)-Count(qp)-Count(qn);
            tested[n]++; maximum[n]=Math.Max(maximum[n],delta);
            if(delta>0) throw new Exception("Found positive product surplus.");
            if(delta!=0) continue;
            balanced[n]++;
            var signs=new int[m];
            for(int i=0;i<n;i++) signs[a.Index[i]] |= 1<<a.Sign[i];
            bool same=mirrored, opposite=mirrored;
            for(int i=0;i<m;i++) {
                int mask=signs[m-1-i];
                same &= signs[i]==mask;
                opposite &= signs[i]==(((mask&1)<<1)|((mask&2)>>1));
            }
            if(same || opposite) continue;
            asymmetric[n]++;
            if(n==5) {
                int[][] models={new int[]{0,1,2,4,5},new int[]{0,1,3,4,5}};
                bool matches=false;
                foreach(int[] e in models) {
                    if(m!=5) continue;
                    bool aligned=true, alternating=true, common=true;
                    for(int i=0;i<m;i++) {
                        aligned &= First(Combine(5,x[i],-e[i],x[m-1]))<0;
                        common &= signs[i]==signs[0];
                        alternating &= ((signs[i]!=signs[0]) == ((e[i]&1)!=0));
                    }
                    matches |= aligned && (common || alternating);
                }
                if(!matches) throw new Exception("Unexpected five-element balance family.");
            }
        }
    }
    void Visit(Equation[] rows,int last,long[][] gaps) {
        ranks[rows.Length]++; Scan(rows,gaps);
        if(rows.Length+1>=d) return;
        // Extend the lexicographically first independent list of forms
        // vanishing on this subspace. A residual direction occurring before
        // the last chosen index would give an earlier basis for its child.
        var directions=new HashSet<string>();
        for(int j=0;j<forms.Count;j++) {
            long[] r=(long[])forms[j].Clone();
            foreach(var row in rows) r=Cancel(r,row);
            if(First(r)<0) continue;
            Primitive(r,true);
            if(!directions.Add(Key(r)) || j<=last) continue;
            var next=Append(rows,r);
            var B=Kernel(next); positivityTests++;
            if(Positive(B)) Visit(next,j,B);
        }
    }
    public static void Run() { Run(null); }
    public static void Run(Action<int,ulong[,],ulong[,]> visitor) {
        for(int m=1;m<=7;m++) {
            var v=new VerifyFlats(m); var empty=new Equation[0];
            v.observer=visitor;
            v.Visit(empty,-1,v.Kernel(empty));
            Console.WriteLine("m={0} rank-counts={1} feasibility-calls={2}",m,String.Join(",",v.ranks),v.positivityTests);
            for(int n=1;n<=7;n++) if(v.tested[n]!=0)
                Console.WriteLine("  n={0} tests={1} max={2} balanced={3} asymmetric={4}",
                    n,v.tested[n],v.maximum[n],v.balanced[n],v.asymmetric[n]);
        }
    }
}
