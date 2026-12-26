using System;
using System.Collections.Generic;

// Scan every normalized additive configuration. Run with the PowerShell
// command in REPRODUCE.md. The computation uses only the standard library.
public static class SmallJointPrime {
    static int p, k;
    static ulong mask;
    static int[] points, inverse;
    static long supports, additive;
    static readonly SortedDictionary<string,string> hits = new SortedDictionary<string,string>();

    static ulong Rotate(ulong x, int j) {
        return ((x << j) | (x >> (p - j))) & mask;
    }
    static int Count(ulong v) {
        v -= (v >> 1) & 0x5555555555555555UL;
        v = (v & 0x3333333333333333UL) + ((v >> 2) & 0x3333333333333333UL);
        v = (v + (v >> 4)) & 0x0F0F0F0F0F0F0F0FUL;
        return (int)(unchecked(v * 0x0101010101010101UL) >> 56);
    }
    static void Record(int[] a, int sums, int differences, int products, int quotients) {
        string best = null;
        int same = 0;
        foreach (int x in a) {
            int[] v = Array.ConvertAll(a, y => inverse[x] * y % p);
            Array.Sort(v);
            string code = string.Join(",", Array.ConvertAll(v, y => y.ToString("D2")));
            int order = String.CompareOrdinal(code,best);
            if (best == null || order < 0) { best = code; same = 1; }
            else if (order == 0) same++;
        }
        string value = string.Join(" ", new int[] {sums,differences,products,quotients,(p-1)/same});
        if (hits.ContainsKey(best) && hits[best] != value) throw new Exception("orbit mismatch");
        hits[best] = value;
    }
    static void Test(ulong bits) {
        supports++;
        ulong differences = bits;
        for (int i=1; i<k; i++) {
            differences |= Rotate(bits,p-points[i]);
            if (differences == mask) return;
        }
        ulong sums=bits;
        for (int i=1; i<k; i++) sums |= Rotate(bits,points[i]);
        int sd = Count(sums), dd = Count(differences);
        if (sd <= dd) return;
        additive++;
        int[] a = new int[k];
        for (int t=0; t<p; t++) {
            if ((bits & (1UL << ((p-t)%p))) != 0) continue;
            for (int i=0; i<k; i++) a[i]=(points[i]+t)%p;
            ulong products=0, quotients=0;
            for (int i=0; i<k; i++) for (int j=0; j<k; j++) {
                products |= 1UL << (a[i]*a[j]%p);
                quotients |= 1UL << (a[i]*inverse[a[j]]%p);
            }
            int pc=Count(products), qc=Count(quotients);
            if (pc>qc) Record(a,sd,dd,pc,qc);
        }
    }
    static void Choose(int i,int first,ulong bits) {
        if (i == k) {Test(bits); return;}
        for (int x=first;x<=p-k+i; x++) {
            points[i]=x;
            Choose(i+1,x+1,bits|(1UL<<x));
        }
    }
    public static void Run() {
        foreach (int prime in new int[]{2,3,5,7,11,13,17,19,23,29,31,37,41,43,47}) {
            p=prime; mask=(1UL<<p)-1; inverse=new int[p]; inverse[1]=1;
            for (int x=2;x<p;x++) inverse[x]=p-(p/x)*inverse[p%x]%p;
            foreach (int size in new int[]{8,9}) {
                k=size; points=new int[k]; points[1]=1;
                supports=0; additive=0; hits.Clear();
                if (k<=p-1) Choose(2,2,3);
                Console.WriteLine("SCAN "+p+" "+k+" "+supports+" "+additive+" "+hits.Count);
                foreach (var item in hits) Console.WriteLine("HIT "+p+" "+k+" "+item.Key+" "+item.Value);
            }
        }
    }
}
