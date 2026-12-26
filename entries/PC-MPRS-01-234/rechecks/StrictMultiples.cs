// Independent algorithm: lcm contributions propagated to STRICT multiples.
// For an odd prime p=2m+1>3, A397607 iff
// lcm({d<m : d|m and 2d+1 prime})=m.  Empty lcm is 1.
// This does not factor or enumerate the divisors of any individual p-1.
using System;
using System.Collections;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Text;

class StrictMultiples {
    static uint Gcd(uint a, uint b) {
        while (b != 0) { uint t=a%b; a=b; b=t; }
        return a;
    }
    static void Main(string[] args) {
        int X = args.Length > 0 ? int.Parse(args[0]) : 100000000;
        string path = args.Length > 1 ? args[1] : "strict_multiples.json";
        int M = (X-1)/2;
        Stopwatch timer = Stopwatch.StartNew();
        BitArray composite = new BitArray(M+1);
        composite[0]=true; // 1 is not prime.
        for (int i=1; (long)(2*i+1)*(2*i+1)<=X; i++) {
            if (composite[i]) continue;
            int p=2*i+1;
            for (long j=((long)p*p-1)/2; j<=M; j+=p) composite[(int)j]=true;
        }
        uint[] L = new uint[M+1];
        for (int m=0; m<=M; m++) L[m]=1;
        long updates=0;
        for (int d=2; d<=M/2; d++) {
            if (!composite[d]) {
                for (int m=2*d; m<=M; m+=d) {
                    uint old=L[m];
                    if (old==(uint)m || old%(uint)d==0) continue;
                    L[m]=(uint)((ulong)(old/Gcd(old,(uint)d))*(uint)d);
                    if (L[m]>(uint)m || m%L[m]!=0)
                        throw new Exception("Divisibility invariant failed");
                    updates++;
                }
            }
            if (d%5000000==0) {
                Console.WriteLine("progress d="+d+" seconds="+timer.Elapsed.TotalSeconds.ToString("F1"));
            }
        }
        int[] cutoffs = {1000,10000,100000,1000000,10000000,100000000,1000000000};
        int[] rows = new int[cutoffs.Length];
        int[] primeRows = new int[cutoffs.Length];
        List<int> first10000 = new List<int>();
        int count=0, primes=1;
        int next=0;
        for (int m=1; m<=M; m++) {
            int p=2*m+1;
            while(next<cutoffs.Length && cutoffs[next]<p) {
                rows[next]=count; primeRows[next]=primes; next++;
            }
            if(composite[m]) continue;
            primes++;
            if(m>1 && L[m]==(uint)m) {
                count++;
                if(first10000.Count<10000) first10000.Add(p);
            }
        }
        while(next<cutoffs.Length && cutoffs[next]<=X) {
            rows[next]=count; primeRows[next]=primes; next++;
        }
        string bfile = args.Length > 2 ? args[2] : "b397607.txt";
        int checkedRows=0;
        foreach(string line in File.ReadAllLines(bfile)) {
            string t=line.Trim(); if(t.Length==0 || t.StartsWith("#")) continue;
            string[] parts=t.Split((char[])null,StringSplitOptions.RemoveEmptyEntries);
            if (parts.Length != 2 || checkedRows >= first10000.Count)
                throw new InvalidDataException("Unexpected b-file row " + (checkedRows+1));
            int index=int.Parse(parts[0]), value=int.Parse(parts[1]);
            if(index!=checkedRows+1 || value!=first10000[checkedRows])
                throw new Exception("Official b-file mismatch at "+index);
            checkedRows++;
        }
        if (first10000.Count != 10000 || checkedRows != 10000)
            throw new InvalidDataException("The sieve and the b-file must each supply 10000 terms.");
        StringBuilder sb=new StringBuilder();
        sb.Append("{\n  \"algorithm\":\"strict-multiple lcm propagation on m=(p-1)/2\",\n");
        sb.Append("  \"limit\":"+X+",\n  \"seconds\":"+timer.Elapsed.TotalSeconds.ToString("F3",System.Globalization.CultureInfo.InvariantCulture)+",\n");
        sb.Append("  \"lcm_changed\":"+updates+",\n  \"official_bfile_rows_matched\":"+checkedRows+",\n  \"counts\":[\n");
        bool first=true;
        for(int j=0;j<cutoffs.Length;j++) if(cutoffs[j]<=X) {
            if(!first) sb.Append(",\n"); first=false;
            sb.Append("    {\"x\":"+cutoffs[j]+",\"prime_count\":"+primeRows[j]+",\"A397607_count\":"+rows[j]+"}");
        }
        sb.Append("\n  ]\n}\n");
        File.WriteAllText(path,sb.ToString(),new UTF8Encoding(false));
        Console.WriteLine(sb.ToString());
    }
}
