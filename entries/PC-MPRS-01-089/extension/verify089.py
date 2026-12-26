"""Test the rectangular formula by clearing denominators and enumerating minors."""
from fractions import Fraction
from itertools import combinations
from math import factorial, gcd, lcm, prod

def require(test):
    if not test:
        raise ArithmeticError("verification failed")

def supported(z,d):
    # Maximal divisor of z supported on the prime divisors of d.
    v = z
    while (g := gcd(v,d)) > 1:
        v //= g
    return z//v

def prediction(M,N,a,d):
    g = gcd(a,d)
    a,d = a//g,d//g
    out = []
    for k in range(1,min(M,N)+1):
        L = lcm(*range(k,M+N-k+1))
        P = lcm(*(a+d*j for j in range(k-1,M+N-k)))
        top = d**(2*k-2)*supported(factorial(k-1),d)**2
        out.append(Fraction(top,g*lcm(L//supported(L,d),P)))
    return out

def determinant(rows):
    # Fraction-free elimination. Every leading square submatrix in this test
    # is nonsingular, so there is no need to choose a different pivot.
    A = [list(row) for row in rows]
    n = len(A)
    prev = 1
    for t in range(n-1):
        pivot = A[t][t]
        require(pivot != 0)
        for i in range(t+1,n):
            for j in range(t+1,n):
                A[i][j],rem = divmod(A[i][j]*pivot - A[i][t]*A[t][j],prev)
                require(rem == 0)
        prev = pivot
    return A[-1][-1]

def observed(M,N,a,d):
    D = lcm(*(a+d*h for h in range(M+N-1)))
    rows = [[D//(a+d*(i+j)) for j in range(N)] for i in range(M)]
    previous = 1
    values = []
    count = 0
    for k in range(1,min(M,N)+1):
        divisor = 0
        for I in combinations(range(M),k):
            for J in combinations(range(N),k):
                mat = [[rows[i][j] for j in J] for i in I]
                divisor = gcd(divisor,determinant(mat))
                count += 1
        require(divisor > 0 and divisor%previous == 0)
        values.append(Fraction(divisor,D*previous))
        previous = divisor
    return values,count

def main():
    tests = minors = 0
    for M in range(1,6):
        for N in range(1,8):
            for d in (1,2,3,4,5,6,10,12):
                for a in (-23,-11,-7,-4,-1,1,2,3,5,6,12,31):
                    if any(a+d*h == 0 for h in range(M+N-1)):
                        continue
                    values,c = observed(M,N,a,d)
                    require(values == prediction(M,N,a,d))
                    require(all((y/x).denominator == 1 for x,y in zip(values,values[1:])))
                    tests += 1
                    minors += c
    print("Matrices",tests,"nonempty square minors",minors)
    for params in [(4,4,2,3),(2,4,1,1),(3,5,-7,3),(5,3,12,6)]:
        print(params,[str(z) for z in prediction(*params)])
    # The reduced determinant numerator for the coprime square specialization.
    for n in range(16):
        for d in range(1,24):
            for a in range(1,17):
                if gcd(a,d) > 1:
                    continue
                D = lcm(*(a+d*h for h in range(2*n+1)))
                M = [[D//(a+d*(i+j)) for j in range(n+1)] for i in range(n+1)]
                v = Fraction(determinant(M),D**(n+1))
                require(v.numerator == d**(n*(n+1))*prod(supported(factorial(j),d)**2 for j in range(n+1)))
    print("Square determinant comparison passed through n = 15.")

if __name__ == "__main__":
    main()
