# Quantum Computing Programming

A hands-on repository for learning and practicing quantum computing with Python.

## Overview

This project collects code examples, exercises, and experiments for quantum programming using industry-standard frameworks. It is designed for developers who want to move from classical programming to quantum algorithms, circuits, and simulators.

## Tech Stack

- **Python 3.10+**
- **[Qiskit](https://qiskit.org/)** — IBM's open-source quantum SDK
- **[NumPy](https://numpy.org/)** — numerical computing support

## Getting Started

### 1. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

- **Windows:** `.venv\Scripts\activate`
- **macOS/Linux:** `source .venv/bin/activate`

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the first example

```bash
python examples/bell_state.py
```

## Project Structure

```
quantum-computing-programming/
├── examples/          # Runnable quantum circuit examples
├── requirements.txt   # Python dependencies
└── README.md
```

## Examples

| Example | Description |
|---------|-------------|
| `examples/bell_state.py` | Creates and measures a Bell state (quantum entanglement) |

## Roadmap

- [ ] Superposition and measurement basics
- [ ] Quantum gates and circuit composition
- [ ] Deutsch-Jozsa and Grover algorithms
- [ ] Variational quantum algorithms
- [ ] Running circuits on real quantum hardware

## Author

**Haseeb** — [GitHub](https://github.com/Haseebcodejourney)

## License

MIT
