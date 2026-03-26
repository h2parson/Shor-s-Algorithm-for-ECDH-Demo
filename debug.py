import math

# Curve parameters
p = 5
a = 3
b = 2
curve_order = 3

# Base point
P = [2,1]
point_order = 5

# DLOG challenge
x = 3
Q = [1,1]

# Classical point doubling
def pt_dbl(P):
    if P == "O":
        return "O"

    xp = P[0]
    yp = P[1]

    if yp == 0:
        return "O"

    m = ((3*(xp**2) + a) * pow(2*yp, -1, p)) % p

    x = (pow(m, 2, p) - 2*xp) % p
    y = (m*(xp - x)-yp) % p

    return [x,y]

# Classical point addition
def pt_add(P, Q):
    if P == "O":
        return Q
    
    if Q == "O":
        return P

    xp = P[0]
    yp = P[1]
    xq = Q[0]
    yq = Q[1]

    if xp == xq:
        return "O"

    m = ((yq-yp) * pow(xq-xp, -1, p)) % p

    x = (pow(m, 2, p) - xp - xq) % p
    y = (m*(xp - x)-yp) % p

    return [x,y]

# Classical point doubling
def pt_dbl(P):
    if P == "O":
        return "O"

    xp = P[0]
    yp = P[1]

    if yp == 0:
        return "O"

    m = ((3*(xp**2) + a) * pow(2*yp, -1, p)) % p

    x = (pow(m, 2, p) - 2*xp) % p
    y = (m*(xp - x)-yp) % p

    return [x,y]

# Classical point addition
def pt_add(P, Q):
    if P == "O":
        return Q
    
    if Q == "O":
        return P

    xp = P[0]
    yp = P[1]
    xq = Q[0]
    yq = Q[1]

    if xp == xq:
        return "O"

    m = ((yq-yp) * pow(xq-xp, -1, p)) % p

    x = (pow(m, 2, p) - xp - xq) % p
    y = (m*(xp - x)-yp) % p

    return [x,y]

# Point addition which handles both doubling and normal cases
def safe_add(P,Q):
    if P == "O":
        return Q
    elif Q == "O":
        return P
    elif P[0]==Q[0] and P[1]==Q[1]:
        return pt_dbl(P)
    else:
        return pt_add(P,Q)

# Point multiplication
def pt_mult(a, P):
    if a == 0:
        return "O"
    elif a == 1:
        return P

    Q = "O"
    a_bits = math.floor(math.log2(a))+1

    for i in range(a_bits-1, -1, -1):
        # double Q
        Q = safe_add(Q,Q)

        # conditionally add P
        if ((1<<i)&a):
            Q = safe_add(Q,P)
    
    return Q

print(pt_mult(2,P))