"""Grover's search algorithm for a small 2-qubit database."""

import math
import sys

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def apply_oracle(circuit: QuantumCircuit, marked_state: str) -> None:
    """Mark a single computational basis state using phase kickback."""
    for index, bit in enumerate(reversed(marked_state)):
        if bit == "0":
            circuit.x(index)
    circuit.h(1)
    circuit.cx(0, 1)
    circuit.h(1)
    for index, bit in enumerate(reversed(marked_state)):
        if bit == "0":
            circuit.x(index)


def apply_diffusion(circuit: QuantumCircuit, num_qubits: int) -> None:
    circuit.h(range(num_qubits))
    circuit.x(range(num_qubits))
    circuit.h(num_qubits - 1)
    circuit.cx(0, num_qubits - 1)
    circuit.h(num_qubits - 1)
    circuit.x(range(num_qubits))
    circuit.h(range(num_qubits))


def build_grover_circuit(num_qubits: int, marked_state: str, iterations: int) -> QuantumCircuit:
    circuit = QuantumCircuit(num_qubits, num_qubits)
    circuit.h(range(num_qubits))
    for _ in range(iterations):
        apply_oracle(circuit, marked_state)
        apply_diffusion(circuit, num_qubits)
    circuit.measure(range(num_qubits), range(num_qubits))
    return circuit


def main() -> None:
    num_qubits = 2
    marked_state = "11"
    iterations = max(1, int((math.pi / 4) * math.sqrt(2**num_qubits)))

    circuit = build_grover_circuit(num_qubits, marked_state, iterations)
    simulator = AerSimulator()
    counts = simulator.run(circuit, shots=1024).result().get_counts()

    print(f"Grover search (marked state |{marked_state}>, iterations={iterations})")
    print(circuit.draw(output="text", fold=-1))
    print("\nMeasurement counts (1024 shots):")
    for state, count in sorted(counts.items(), key=lambda item: -item[1]):
        print(f"  |{state}>: {count}")


if __name__ == "__main__":
    main()
