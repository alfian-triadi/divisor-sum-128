from math import gcd, isqrt
from glob import glob

P = []
for i in range(2, 1000):
    if all(i % p for p in P if p * p <= i):
        P.append(i)


def prime(n):
    for p in P[:12]:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in P[:12]:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    # n is odd here: fac already divided out every prime below 1000.
    for c in range(1, 100):
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g < n:
            return g


def fac(n, f):
    for p in P:
        if p * p > n:
            break
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
    if n == 1:
        return
    r = isqrt(n)
    if r * r == n:
        fac(r, f)
        fac(r, f)
        return
    if prime(n):
        f[n] = f.get(n, 0) + 1
        return
    d = rho(n)
    fac(d, f)
    fac(n // d, f)


def sigma(n):
    f = {}
    fac(n, f)
    s = 1
    for p, e in f.items():
        s *= (p ** (e + 1) - 1) // (p - 1)
    return s


path = glob('/input/*.in')[0]
a = list(map(int, open(path).read().split()))
out = path.replace('/input/', '/output/')[:-2] + 'out'
open(out, 'w').write('\n'.join(map(str, map(sigma, a[1:a[0] + 1]))) + '\n')
