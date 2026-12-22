"""Count ordinary sums xy=a mod 2^e in square-root time for both a=+1 and -1."""
from fractions import Fraction


def floor_sum(length, modulus, slope, intercept):
    """Sum floor((slope*j+intercept)/modulus), j=0,...,length-1."""
    result = 0
    if intercept < 0:
        quotient, intercept = divmod(intercept, modulus)
        result += length*quotient
    while True:
        if slope >= modulus:
            quotient, slope = divmod(slope, modulus)
            result += (length-1)*length//2*quotient
        if intercept >= modulus:
            quotient, intercept = divmod(intercept, modulus)
            result += length*quotient
        top = slope*length+intercept
        if top < modulus:
            return result
        length, intercept = divmod(top, modulus)
        slope, modulus = modulus, slope


def block_count(length, modulus, slope, intercept):
    """Count 0<=j<length with (slope*j+intercept) mod modulus < length."""
    return floor_sum(length, modulus, slope, intercept) - floor_sum(
        length, modulus, slope, intercept-length)


def new_state():
    return {"saturated_B":0, "saturated_D":0, "layers":{}}


def make_counts(e):
    n = 1 << e
    width = 1 << ((e+1)//2)
    block_size = n//width
    states = {a:new_state() for a in (1,-1)}
    for residue in range(1,width,2):
        inverse = pow(residue,-1,n)
        invsquare = (inverse*inverse) % block_size
        for a, state in states.items():
            difference = (residue*residue-a) % n
            v = (difference & -difference).bit_length()-1 if difference else e
            if 2*v >= e:
                h = (residue+a*inverse) % n
                state["saturated_B"] += 1
                state["saturated_D"] += h < residue or h > n-width+residue
                continue
            length = block_size >> v
            base = (-a*inverse % n)//width
            slope = (a*invsquare) % block_size
            roots, small = state["layers"].get(v, (0,0))
            state["layers"][v] = (roots+block_size, small+block_count(
                length,block_size,slope,base))
    final = {}
    for a, state in states.items():
        B, D = state["saturated_B"], state["saturated_D"]
        for v, (roots, small) in state["layers"].items():
            assert roots % (2 << v) == 0 and small % 2 == 0
            B += roots // (2 << v)
            D += small // 2
        final[a] = {"B":B,"single":D,"ordinary":2*B-D}
    return final


def brute(e):
    n = 1<<e
    sums = {a:set() for a in (1,-1)}
    for x in range(1,n,2):
        y = pow(x,-1,n)
        sums[1].add(x+y)
        sums[-1].add(x+n-y)
    return {a:{"B":len({s%n for s in ss}),"single":2*len({s%n for s in ss})-len(ss),
               "ordinary":len(ss)} for a,ss in sums.items()}


def main():
    expected = [(2,1),(4,1),(4,3),(8,5),(8,13),(12,21),(16,53),(28,97),
                (44,205),(84,393),(162,797),(328,1549),(652,3089)]
    above, below = [], []
    print('e S(1) S(-1) S(-1)-4S(1) 5S(1)-S(-1)')
    for e in range(1, 40):
        values = make_counts(e)
        if e <= 18:
            assert values == brute(e)
        S, T = (values[a]['ordinary'] for a in (1,-1))
        if 2 <= e <= 14:
            assert (S,T) == expected[e-2]
        if e >= 10:
            assert 4*S < T < 5*S
            above.append((T-4*S,e))
            below.append((5*S-T,e))
        else:
            assert T < 4*S
        print(e,S,T,T-4*S,5*S-T,flush=True)
    assert min(above) == (29,10) and min(below) == (13,12)
    # Explicit bounds for the infinite range starting at exponent 38.
    F = Fraction
    e = 38
    polynomial = 9*(F(1,2)+F(7*e,120))*(F(7,6)+F(7*e,30))
    coeff = 5*(F(1,24)-sum(F(1,8**v) for v in (3,4,5))-F(1,3072))-F(3,16)
    assert coeff == F(793,98304) and polynomial == F(49063,200)
    assert polynomial/2**20+F(32,2**38)<F(1,48)
    assert F(31,2)*polynomial/2**19+F(20,2**38)<coeff
    assert F(39,38)**4 < 2


if __name__ == '__main__':
    main()
