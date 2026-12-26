"""Exact integer witness for PC-MPRS-01-010. Run with python-flint 0.8.0."""
import hashlib
from flint import fmpz as Z

n = 1 << 19
K = 4 * n
p = 11 * n // 2
W = Z(1) << p

def require(test):
    if not test:
        raise ArithmeticError("certificate check failed")

def series(a, b):
    if b - a == 1:
        return Z(n * n), Z(b), Z(1), Z(n * n), Z(n * n)
    m = (a+b)//2
    u,r,h,t,v = series(a,m)
    w,s,j,l,y = series(m,b)
    ss = s*s
    return (u*w, r*s, h*s+j*r, t*ss+u*l,
            v*ss*s+u*(r*y+h*l*s))

def exponent_input():
    u,r,h,t,v = series(0,K)
    total = t + r*r
    require((K+1)*W*u < total)
    a = (W*v)//(r*total)
    require(2 < a < 32*W-3)
    return a

def taylor(x, d, a, b):
    if b-a == 1:
        return x, Z(b) << d, x
    m = (a+b)//2
    u,r,t = taylor(x,d,a,m)
    v,s,z = taylor(x,d,m,b)
    return u*v, r*s, t*s+u*z

def exp_piece(q):
    # Decompose q / 2^(p+64) into a sum of positive dyadic blocks.
    L = H = W
    depth = p+64
    d = 128
    while True:
        d = min(d,depth)
        x = q >> (depth-d)
        q -= x << (depth-d)
        if x:
            # The first block is below 2^-59. Later blocks are below 2^-prev.
            if d == 128:
                prev = 59
            require(x << prev < Z(1) << d)
            k = (p+prev-1)//prev
            u,r,t = taylor(x,d,0,k)
            low = (W*(r+t))//r
            L = (L*low) >> p
            H = (H*(low+3)+W-1) >> p
        prev = d
        if d == depth:
            break
        d *= 2
    require(q == 0)
    # Include the uncertainty in the input to the scaled exponential.
    H += 1
    for _ in range(64):
        L = (L*L) >> p
        H = (H*H+W-1) >> p
    return L,H


def bounds():
    a = exponent_input()
    L,H = exp_piece(a-1)
    return L,H,n*W

def bracket(l,b,h,d):
    """Columns bracketing the given open interval, with interior mediant."""
    A, B, C, D = 0, 1, 1, 0
    width = (b*h-l*d).bit_length()
    while True:
        size = max(l.bit_length(), b.bit_length(), h.bit_length(), d.bit_length())
        bits = 2*size - width
        if min(bits, size) > 768:
            s = size-min(size, bits)//2
            a, f = l >> s, (b >> s)+1
            c, g = (h >> s)+1, d >> s
            if a >= f or c <= g:
                u,v,w,z = bracket(a,f,c,g)
                require(v*w-u*z==1 and v*l>=u*b and w*d>=z*h)
                l,b = v*l-u*b,w*b-z*l
                h,d = v*h-u*d,w*d-z*h
                A,B,C,D = A*v+C*u,B*v+D*u,A*z+C*w,B*z+D*w
                continue
        require(l>=0 and b>0 and h>0 and d>=0)
        if l >= b:
            q = l//b
            l -= q*b
            h -= q*d
            A += q*C
            B += q*D
        elif h <= d:
            q = d//h
            b -= q*l
            d -= q*h
            C += q*A
            D += q*B
        else:
            return A,B,C,D

def verify(l,h,N,A,B,C,D):
    require(0 < l < h < 2*N)
    require(min(A,B,C,D) > 0)
    require(B*C-A*D == 1)
    require(A*N <= l*B and h*D <= C*N)
    require(l*(B+D) < N*(A+C) < h*(B+D))
    return A+B+C+D-2

def describe(l,h,N):
    A,B,C,D = bracket(l,N,h,N)
    bound = verify(l,h,N,A,B,C,D)
    require(Z(10)**434012 <= bound < Z(10)**434013)
    # All integers are serialized in lower-case hexadecimal without leading zeros.
    for k,v in zip(["L","H","N","A","B","C","D","limit"],[l,h,N,A,B,C,D,bound]):
        print(k,hashlib.sha256(v.str(16).encode("ascii")).hexdigest())
    size = len(str(bound))-1
    print("Exponent",size)
    print("Leading digits",bound//(Z(10)**(size-19)))
    print("Width in grid units",h-l)

if __name__ == "__main__":
    describe(*bounds())
