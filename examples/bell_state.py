"""Create and measure a Bell state using Qiskit."""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def build_bell_circuit() -> QuantumCircuit:
    circuit = QuantumCircuit(2, 2)
    circuit.h(0)
    circuit.cx(0, 1)
    circuit.measure([0, 1], [0, 1])
    return circuit


def main() -> None:
    circuit = build_bell_circuit()
    simulator = AerSimulator()
    result = simulator.run(circuit, shots=1024).result()
    counts = result.get_counts()

    print("Bell State Circuit")
    print(circuit.draw(output="text"))
    print("\nMeasurement counts (1024 shots):")
    for state, count in sorted(counts.items()):
        print(f"  |{state}>: {count}")


if __name__ == "__main__":
    main()
