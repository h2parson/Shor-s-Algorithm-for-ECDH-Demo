# Elliptic curve parameters
# Curve: y^2 = x^3 + ax + b (mod p)
a = 3
b = 2
p = 5

# Define the elliptic curve over a finite field
E = EllipticCurve(GF(p), [a, b])


# Define points P and Q on the curve
P = E([2, 1])
Q = E([1, 1])

# Print the points
print(f"Curve: y^2 = x^3 + {a}x + {b} (mod {p})")
print(f"P = {P}")
print(f"Q = {Q}")

# Compute and print point addition
R = P + Q
print(f"\nP + Q = {R}")

# Bonus: scalar multiplication
print(f"\n2P = {2*P}")
print(f"3P = {3*P}")
print(f"4P = {4*P}")

print(P.order())