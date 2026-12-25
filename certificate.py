# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///
"""Finite verification for README.md, using only exact arithmetic."""
from fractions import Fraction
from math import factorial, gcd, lcm, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("This certificate requires assertions enabled.")

L0, L1 = 47288, 110648
delta = L1 - L0
offset = int(Path(__file__).with_name("offset.txt").read_text(encoding="ascii"))
splits = [(1, 1, 326, 254), (-2, 3, 243, 397), (3, 4, 186, 66)]
# In the order of the linear coefficients specified in README.md.
bridges = [
    7374909860, 1597960, 14984845798288960, 1056494390449660,
    7891316493053200231982942, 321027845688060, 230272480137008832492, 7774070,
    451505522047374859853943, 6939936, 212623009726919, 26927203987728,
    91148041259628626773826, 110336, 397147502904028909216, 739046354,
]


def block(w, L):
    """Each candidate is recorded as numerator, denominator, two exponents."""
    t = 2*w
    x = 2*w*w + w + L//2
    y = 2*w*w - w + L//2
    u = x*x - x + 1
    v = y*y - y + 1
    G = lambda z: z**4 + z**3 + z*z + z + 1
    values = [
        (x, 1, 5, 4), (y, 1, 5, 4),
        (u+1, 2, 1, 0), (G(x), 11, 1, 0), (G(y), 11, 1, 0),
        (u, 1, 0, 1), (u+3, L-4, 0, 1), (v, L-1, 0, 1),
    ]
    F = [2*x+2, 2*y+2, 2*x+2*t+2, 2*y-2*t+2]
    constant = Fraction((L-4)*(L-1), 2*11**2)
    for a, b, dx, dy in splits:
        for z, e, d in [(x, 1, dx), (y, -1, dy)]:
            k = d**4 + (4*L - 1 + 4*a)*d*d + 4*a*a - 16*b
            assert k > 0 and k % 16 == 0
            c = k//16
            values.append((z*z+a*z+b, c, 0, 1))
            constant *= 2*c
            for sign in (-1,1):
                F.append(t*t + (e+sign*d)*t + L+a+(d*d+sign*e*d)//2)
    return values, F, constant


def candidates(w):
    V, F, c = block(w, L0)
    W, G, d = block(w, L1)
    V.extend((v, q, j, i) for v, q, i, j in W)
    constant = c/d
    for i, (f, g, a) in enumerate(zip(F, G, bridges, strict=True)):
        b = a-delta
        assert a>b>0 and g-f==delta
        s = int(i>=2)
        V.extend([(f, a, s, 1-s), (g, b, 1-s, s)])
        constant *= Fraction(a,b)**(1-2*s)
    return V, constant


def trim(f):
    while len(f)>1 and f[-1]==0:
        f.pop()
    return f


def multiply(f, g):
    h = [0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):
            h[i+j] += a*b
    return trim(h)


def interpolate(vals):
    # Coefficients in ascending order by forward differences.
    h, b = [0]*len(vals), [1]
    for i in range(len(vals)):
        assert vals[0] % factorial(i) == 0
        for j,c in enumerate(b):
            h[j] += c*(vals[0]//factorial(i))
        b = multiply(b,[-i,1])
        vals = [y-x for x,y in zip(vals,vals[1:])]
    return trim(h)


def remainder(f, g, p):
    h = trim([x%p for x in f])
    while len(h)>=len(g) and h != [0]:
        a = h[-1]*pow(g[-1], -1, p)%p
        i = len(h)-len(g)
        for j,c in enumerate(g):
            h[i+j] = (h[i+j] - a*c)%p
        trim(h)
    return h


def irreducible(f, p):
    # For every j <= degree/2, exclude factors of degree j over F_p.
    if f[-1]%p==0:
        return False
    x = [0,1]
    for _ in range((len(f)-1)//2):
        h = [1]
        for _ in range(p):
            h = remainder(multiply(h,x), f, p)
        x = h
        g = x + [0]*max(0,2-len(x))
        g[1] -= 1
        g = trim([c%p for c in g])
        u = [c%p for c in f]
        while g != [0]:
            u, g = g, remainder(u,g,p)
        if len(u)>1:
            return False
    return True


def formal_H(N, D, i):
    # H((N/D)^i) in the formal prime-power formula, without cancellation.
    return N**i*sum(N**j * D**(i-j) for j in range(i+1)), D**(2*i)


def main():
    values, expected = candidates(0)
    assert len(values)==60 and expected>0
    rows = [candidates(j)[0] for j in range(9)]
    polynomials = [interpolate([r[i][0] for r in rows]) for i in range(60)]
    assert all(f[-1]>0 and v[1]%gcd(*f)==0 for f,v in zip(polynomials,values))
    primitive = [[c//gcd(*f) for c in f] for f in polynomials]
    assert len(set(map(tuple,primitive)))==60
    assert all(any(irreducible(f,p) for p in [2,3,5,7,11,13,17,19,23,29,31])
               for f in primitive)
    degrees = [len(f)-1 for f in polynomials]
    total = sum(degrees)
    assert total==184
    sides = [sum(d*s[i] for d,s in zip(degrees,values)) for i in (2,3)]
    assert sides==[124,124]
    print("60 distinct primitive irreducible numerators of total degree",total)
    print("Input degrees",sides)
    # The candidate numerators have degree <= 8 by their formulas.
    # Check the formal H identity at one point beyond the degree bound.
    for j in range(2*max(sides)+1):
        V,c = candidates(j)
        assert c==expected
        lhs,rhs = 1,1
        for f,(N,D,a,b),(n0,d0,a0,b0) in zip(polynomials,V,values):
            assert (D,a,b)==(d0,a0,b0)
            assert N==sum(v*j**i for i,v in enumerate(f))
            x,y=formal_H(N,D,a)
            z,t=formal_H(N,D,b)
            lhs *= x*t
            rhs *= y*z
        assert lhs * expected.denominator**2 == rhs * expected.numerator**2
    print("Verified formal H ratio equals the square of",expected)
    # w=offset+M*s. All nonconstant coefficients after substitution
    # are divisible by every prime dividing M.
    M = factorial(total) * lcm(*(D for N,D,a,b in values))**2
    for N,D,a,b in candidates(offset)[0]:
        assert N%D==0 and gcd(N//D,M)==1
    print("Local certificate passed. Offset has",len(str(offset)),"digits.")
    print("Substitution modulus has",len(str(M)),"digits.")


if __name__=="__main__":
    main()
