"""Exact rational checks for the explicit Selberg/Harris lower bound."""
from fractions import Fraction as F
from math import factorial
import json


def exp_interval(x):
    x = F(x)
    if x < 0:
        a, b = exp_interval(-x)
        return 1/b, 1/a
    assert x <= 15
    n = 100
    s = sum((x**j/factorial(j) for j in range(n+1)), F())
    tail = x**(n+1)/factorial(n+1) / (1-x/(n+2))
    return s, s+tail


def log_unit(t):
    assert 1 <= t <= 2
    v = (t-1)/(t+1)
    n = 40
    s = 2*sum((v**(2*j+1)/(2*j+1) for j in range(n)), F())
    tail = 2*v**(2*n+1)/((2*n+1)*(1-v*v))
    return s, s+tail


def log_interval(x):
    x = F(x)
    if x < 1:
        a,b = log_interval(1/x)
        return -b,-a
    k = 0
    while x >= 2:
        k += 1
        x /= 2
    a,b = log_unit(x)
    c,d = log_unit(F(2))
    return a+k*c, b+k*d


def main():
    B, K = 860, 200
    # H_N-log(N+1) <= gamma <= H_N-log N, hence Mertens with slack.
    harmonic = sum((F(1,j) for j in range(1,1001)), F())
    gl = harmonic-log_interval(1001)[1]
    gh = harmonic-log_interval(1000)[0]
    assert F(".56") < (1-F(1,2*86**2))*exp_interval(-gh)[0]
    assert (1+F(1,2*86**2))*exp_interval(-gl)[1] < F(".57")

    # Positive log-frequency bounds for the rare large shifted divisors.
    a,u,z = F(".95"),F("1.3"),F(".7")
    assert (u-1)*3 + u*u*F(3,4)/(2*(1-u/2)) < 3
    high = a*(u-1)-u*log_interval(u)[0]
    low = 1-a*(3-2*z)+u*log_interval(1/z)[1]
    assert high < -F(".055") and low < -F(".055")
    assert 84*K < exp_interval(F(".05")*K)[0] and F(".05")*K > 1
    assert (2-z)*(a+F(3,K)) < F("1.26")
    # Independent model Bonferroni remainder < exp(-30*l).
    assert exp_interval(1)[1]*F("1.26")/20 < exp_interval(F("-1.5"))[0]
    assert exp_interval(2-z)[1]+2 < 6
    assert exp_interval(3)[1] < 21 and 12*exp_interval(1-z)[1] < 17
    ln2_lower = log_interval(2)[0]
    geometric_gap = 1-exp_interval(-F(".055")*ln2_lower)[1]
    assert geometric_gap > F(".036") and exp_interval(11)[0] > 55000
    tail = F(2*38,55000)/F(".036")
    assert tail < F(".04")

    assert exp_interval(F('1.5')*(2-z))[1]+2 < 10
    assert 20*exp_interval(1-z)[1] < 28
    assert F(49)*exp_interval(-11)[1] / geometric_gap < F(".025")
    assert F(49)/geometric_gap < 1400
    assert 1400*exp_interval(-11)[1] < F(".025")
    assert exp_interval(-F(".4004"))[0] > F(2,3)
    assert F(".56")*F(2,3)*F(".975") > F(1,3)
    # Four uniform counting ranges, normalized by log(t)*log(min(t,S)).
    vconst = 2*F(3,4)*F(15,16)*F(35,36)*F(".57")**2
    boxes = [
        (1, F(".47"), F(".1"), F(".1"), 2, F(88)),
        (10,F(".47"), F(".1"), F(".1"), 1, F(9)),
        (20,F(".47"), F(".2"), F(1,20), 1, F("5.3")),
        (100,F(".49"), F(".24"), F(1,100), 1, F(4)),
    ]
    for multiple,b,eta,xi,power,constant in boxes:
        v = B*multiple
        kept = 1-(eta+xi+F(6,v))/b
        assert kept > 0 and vconst/(kept*eta**power) + F(".01") < constant
        c = 1-2*b
        assert c*v > 4
        # Monotonicity of v^4 exp(-c v) for v>=B*multiple.
        assert F(2*v**4, 2**int(c*v)) < F(".01")

    # Abel summation, including N(T)/T; log log T = 200.
    assert log_interval(2)[1] < F(".70")
    assert log_interval(5)[1] < F("1.61")
    assert log_interval(100*B)[0] > 11
    assert exp_interval(10)[0] > 400  # suffices for 4/exp(200) < .01
    medium_sum = (F(".01")+88*F(".9")+9*F(".7")+F("5.3")*F("1.61")+4*(K-11))/B
    assert medium_sum < F(".99")
    assert exp_interval(-F(".99")*F("1.001"))[0] > F(".37")
    lower = F(".56")/B * F(".37") * F(".96") / 4
    assert lower > F(1,17500)
    return {"log_S":B,"log_log_T":K,"far_tail_upper":str(tail),
            "rough_middle_reciprocal_sum_upper":str(medium_sum),
            "rough_probability_lower":str(F(".56")/B),
            "conditional_middle_lower":"37/100","far_survival_lower":"24/25",
            "full_density_lower":str(lower),"simple_full_density_lower":"1/17500",
            "external_computational_bound_inputs":[]}


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))

