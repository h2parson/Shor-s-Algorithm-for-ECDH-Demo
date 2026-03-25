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

g = 3
x = 1

N = 4
n = math.ceil(math.log2(N))
Nf = 2**n 

def f(g, x, a, b):
    return (pow(x,a,N) * pow(g,-b,N)) % N

def Uf(g, x):
    Uf_Circ = QuantumCircuit(3*n)

    for a,b in itertools.product(range(N), range(N)):
        # Prepare input to MCX
        for i in range(n):
            # Flip bits in first register so a goes to all 1s
            if not ((1 << i) & a):
                Uf_Circ.x(i)
            # Flip bits in second register so b goes to all 1s
            if not ((1 << i) & b):
                Uf_Circ.x(n+i)

        # Compute function value as c
        c = f(g,x,a,b)

        # Flip bits at 1s in c
        for i in range(n):
            # Flip zero to match bit of c if state is (a,b)
            if ((1 << i) & c):
                Uf_Circ.mcx(list(range(2*n)), 2*n+i)

        # Revert first 2 registers
        for i in range(n):
            # Return first register to original
            if not ((1 << i) & a):
                Uf_Circ.x(i)
            # Return second register to original
            if not ((1 << i) & b):
                Uf_Circ.x(n+i)
        
        Uf_Circ.barrier()
    
    return Uf_Circ
    # return Uf_Circ.to_gate(label=f"{x}^a{g}^-b")

Uf_Circ = Uf(g,x)
# Uf_Circ.decompose(reps=1).draw('mpl')
Uf_Circ.draw('mpl')