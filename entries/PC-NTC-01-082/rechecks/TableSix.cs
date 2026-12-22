using System;
using System.Collections;
public static class TableSix {
    public static void Main() { Run(1000000000); }
    public static void Run(int bound) {
        int M = (bound - 1)/2;
        var composite = new BitArray(M+1);
        var forbidden = new BitArray(M+1);
        composite[0]=true;
        for(int j=1;(2*j+1L)*(2*j+1)<=bound;j++) {
            if(composite[j])continue;
            int p=2*j+1;
            for(int k=(int)((1L*p*p-1)/2);k<=M;k+=p) composite[k]=true;
        }
        for(int d=6;d<=M/2;d++) {
            if(composite[d]||forbidden[d])continue;
            for(int m=2*d;m<=M;m+=d) forbidden[m]=true;
        }
        long[] groups=new long[8];
        int threshold=100000, total=1;
        for(int m=1;m<=M;m++) {
            int p=2*m+1;
            if(p>threshold) {
               Console.WriteLine("bound {0}, pi {1}, c6 {2}, c30 {3}, c42 {4}, c66 {5}",threshold,total,groups[0],groups[1],groups[2],groups[4]);
               threshold*=10;
            }
            if(composite[m])continue;
            total++;
            if(m==1||forbidden[m])continue;
            int mask = (m>2&&m%2==0?1:0) | (m>3&&m%3==0?2:0) | (m>5&&m%5==0?4:0);
            groups[mask]++;
        }
        Console.WriteLine("bound {0}, pi {1}, c6 {2}, c30 {3}, c42 {4}, c66 {5}",bound,total,groups[0],groups[1],groups[2],groups[4]);
    }
}
