"""A size/height preserving correspondence underlying the Reid stack identity.

A composition is a tuple of positive integers.  The empty alternating
composition is valid. Stacks represented here are nonempty with no marked peak.
"""
from itertools import zip_longest


def validate_parts(parts):
    if any(type(x) is not int or x <= 0 for x in parts):
        raise ValueError("parts must be positive integers")


def conjugate(parts):
    """Conjugate a weakly decreasing partition, including the empty one."""
    if not parts:
        return ()
    if any(a < b for a, b in zip(parts, parts[1:])):
        raise ValueError("partition must be weakly decreasing")
    return tuple(sum(v >= level for v in parts) for level in range(1, parts[0]+1))


def interleave(odd, even):
    if not (len(even) <= len(odd) <= len(even) + 1):
        raise ValueError("alternating subsequences have incompatible lengths")
    return tuple(v for pair in zip_longest(odd, even) for v in pair if v is not None)


def encode(stack):
    """Return (alternating composition, number of times the first peak can drop)."""
    stack = tuple(stack)
    validate_parts(stack)
    if not stack:
        raise ValueError("stack must be nonempty")
    H = max(stack)
    j = stack.index(H)
    left, right = stack[:j][::-1], stack[j+1:]
    if any(a < b for arm in (left,right) for a,b in zip(arm,arm[1:])):
        raise ValueError("stack must be weakly unimodal")
    a = left[0] if left else 0
    b = right[0] if right else 0
    if a >= b:
        P, Q = (((a,) if a else ()) + right), left
    else:
        P, Q = right, (((b-1,) if b > 1 else ()) + left)
    slack = H - max(a+1, b)
    return interleave(conjugate(P), conjugate(Q)), slack


def decode(alternating, slack):
    """Recover the unmarked stack, using parity to select the inverse branch."""
    alternating = tuple(alternating)
    validate_parts(alternating)
    if type(slack) is not int or slack < 0:
        raise ValueError("slack must be a nonnegative integer")
    P = conjugate(alternating[::2])
    Q = conjugate(alternating[1::2])
    if len(alternating) % 2 == 0:
        left, right = Q, P[1:]
    else:
        left, right = Q[1:], P
    H = 1 + slack + len(alternating)//2
    return left[::-1] + (H,) + right


if __name__ == "__main__":
    for stack in [(1,), (1,1,1), (1,2,5,3,1), (1,3,5,2)]:
        comp, s = encode(stack)
        print(stack, "<->", (comp, s))
        assert decode(comp, s) == stack
