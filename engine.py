"""Educational software generators, never a physical QRNG."""
import random
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

METHODS = ('classical', 'quantum')

def circuit():
    qc = QuantumCircuit(3, 3)
    qc.h([0, 1, 2])
    qc.measure([0, 1, 2], [0, 1, 2])
    return qc

def generate(method, n, seed):
    if method not in METHODS or type(n) is not int or not 1 <= n <= 100000:
        raise ValueError('Invalid method or draw count')
    if type(seed) is not int or not 0 <= seed < 2**32:
        raise ValueError('Seed must be a 32-bit unsigned integer')
    if method == 'classical':
        rng = random.Random(seed)
        return [rng.randrange(8) for _ in range(n)]
    backend = AerSimulator(method='statevector', max_parallel_threads=1)
    result = backend.run(circuit(), shots=n, memory=True, seed_simulator=seed).result()
    # Qiskit memory is c2 c1 c0. Binary 111 maps to No Winner, without rerolls.
    return [int(bits, 2) for bits in result.get_memory()]
