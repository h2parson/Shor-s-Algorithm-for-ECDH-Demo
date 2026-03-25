import random

# conda activate sage
# sage generateSmallCurve.sage

import random

# Parameters
p_min = 4
p_max = 200
order_min = 3
order_max = 100
qmin = 3
qmax = 5

def random_curve(p):
    while True:
        a = randint(0, p-1)
        b = randint(0, p-1)
        if (4*a^3 + 27*b^2) % p != 0:
            return a, b

def find_point(E, qmin):
    points = list(E.points())
    candidates = [pt for pt in points if pt != E(0)]
    random.shuffle(candidates)
    for pt in candidates:
        if pt.order() >= qmin and pt.order() <= qmax:
            return pt
    return None

# Search over primes p in range
found = False
for p in Primes():
    if p < p_min:
        continue
    if p > p_max:
        break

    F = GF(p)
    # Try a few random curves for this p
    for _ in range(20):
        a, b = random_curve(p)
        E = EllipticCurve(F, [a, b])
        curve_order = E.order()

        if order_min <= curve_order <= order_max:
            pt = find_point(E, qmin)
            if pt is not None:
                found = True
                break
    if found:
        break

if found:
    pt_order = pt.order()
    k = randint(3, pt_order - 1)
    public_point = k * pt

    print(f"Prime:       p = {p}")
    print(f"Curve:       y^2 = x^3 + {a}x + {b}  over GF({p})")
    print(f"Curve order: {curve_order}")
    print(f"\nBase point:        {pt}")
    print(f"Base point order:  {pt_order}")
    print(f"\nPrivate key (k):   {k}")
    print(f"Public point (kG): {public_point}")
else:
    print("No suitable curve found in the given ranges. Try widening the search parameters.")


'''
A nice small example:
Prime:       p = 3
Curve:       y^2 = x^3 + 1x + 0  over GF(3)
Curve order: 4

Base point:        (2 : 2 : 1)
Base point order:  4

Private key (k):   3
Public point (kG): (2 : 1 : 1)
'''