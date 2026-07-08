"""Deutsch-Jozsa algorithm: detect constant vs balanced oracles."""

import sys

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def apply_oracle(circuit: QuantumCircuit, n: int, balanced: bool) -> None:
    """Apply a constant or balanced oracle on n input qubits plus one ancilla."""
    ancilla = n
    if balanced:
        for i in range(n):
            circuit.cx(i, ancilla)
    else:
        circuit.x(ancilla)


def build_deutsch_jozsa_circuit(n: int, balanced: bool) -> QuantumCircuit:
    circuit = QuantumCircuit(n + 1, n)
    circuit.x(n)
    circuit.h(range(n + 1))
    apply_oracle(circuit, n, balanced)
    circuit.h(range(n))
    circuit.measure(range(n), range(n))
    return circuit


def classify(counts: dict[str, int], n: int) -> str:
    zero_state = "0" * n
    if counts.get(zero_state, 0) > 0:
        return "constant"
    return "balanced"


def run_demo(n: int = 2, balanced: bool = True, shots: int = 1024) -> None:
    circuit = build_deutsch_jozsa_circuit(n, balanced)
    simulator = AerSimulator()
    counts = simulator.run(circuit, shots=shots).result().get_counts()

    oracle_type = "balanced" if balanced else "constant"
    print(f"Deutsch-Jozsa ({n} input qubits, oracle={oracle_type})")
    print(circuit.draw(output="text", fold=-1))
    print(f"\nTop measurement: {max(counts, key=counts.get)}")
    print(f"Classification: {classify(counts, n)}")
    print(f"Counts: {counts}")


def main() -> None:
    print("=== Balanced oracle ===")
    run_demo(n=2, balanced=True)
    print("\n=== Constant oracle ===")
    run_demo(n=2, balanced=False)


if __name__ == "__main__":
    main()
