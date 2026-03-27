import numpy as np
import matplotlib.pyplot as plt
import math
from numpy import pi

# import Qiskit libraries

from qiskit import QuantumCircuit, transpile
from qiskit_aer import StatevectorSimulator

# Qiskit visualization libraries
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector

from qiskit_aer import AerSimulator

# import basic plot tools
from qiskit.visualization import plot_histogram

# import QFT block
from qiskit.circuit.library import QFT, UnitaryGate

from qiskit_aer.primitives import Sampler as AerSampler

import itertools

# Curve parameters
p = 5
a = 3
b = 2
curve_order = 5

# Base point
P = [2,1]
point_order = 5

# DLOG challenge
x = 3
Q = [1,1]

# bit lengths of the registers
p_bits = math.floor(math.log2(p))+1
order_bits = math.floor(math.log2(point_order))+1

sz1 = order_bits # First control reg
sz2 = order_bits # Second control reg
sz3 = 2*p_bits+1   # Elliptic curve points

# control register int bound
max_c_val = 2**sz1

circuit_depth = sz1+sz2+sz3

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

# Classical function used in quantum unitary
def f(a,b):
    aQ = pt_mult(a,Q)
    bP = pt_mult(b,P)
    return safe_add(aQ,bP)

def format_pt(P):
    if P == "O":
        return int("0" * (2 * p_bits) + "1", 2)
    
    x, y = P[0], P[1]
    x_bits = format(x, f'0{p_bits}b')[::-1]
    y_bits = format(y, f'0{p_bits}b')[::-1]
    return int(x_bits + y_bits + "0", 2)

# Create unitary gate
def Uf():
    Uf_Circ = QuantumCircuit(circuit_depth)

    for a,b in itertools.product(range(max_c_val), range(max_c_val)):
        # Prepare input to MCX
        for i in range(sz1):
            # Flip bits in first register so a goes to all 1s
            if not ((1 << i) & a):
                Uf_Circ.x(i),
            # Flip bits in second register so b goes to all 1s
            if not ((1 << i) & b):
                Uf_Circ.x(sz1+i)

        # Compute function value as c
        c = f(a,b)

        # Convert to bitstring for register 3
        c = format_pt(c)

        # Flip bits at 1s in c
        for i in range(sz3):
            # Flip zero to match bit of c if state is (a,b)
            if ((1 << i) & c):
                Uf_Circ.mcx(list(range(sz1+sz2)), circuit_depth-1-i)

        # Revert first 2 registers
        for i in range(sz1):
            # Return first register to original
            if not ((1 << i) & a):
                Uf_Circ.x(i)
            # Return second register to original
            if not ((1 << i) & b):
                Uf_Circ.x(sz1+i)
            
        Uf_Circ.barrier()
    
    return Uf_Circ
    return Uf_Circ.to_gate(label=f"aQ + bP")

Uf_Circ = Uf()
Uf_Circ.draw('mpl')
