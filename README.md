# Quantum Computing Programming

A hands-on repository for learning and practicing quantum computing with Python.

## Overview

This project collects code examples, exercises, and experiments for quantum programming using industry-standard frameworks. It is designed for developers who want to move from classical programming to quantum algorithms, circuits, and simulators.

## Tech Stack

- **Python 3.10+**
- **[Qiskit](https://qiskit.org/)** — IBM's open-source quantum SDK
- **[NumPy](https://numpy.org/)** — numerical computing support
- **Jupyter** — interactive notebooks for learning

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

### 3. Run a script example

```bash
python examples/bell_state.py
python examples/deutsch_jozsa.py
python examples/grover.py
```

### 4. Open the notebooks

```bash
jupyter notebook notebooks/
```

## Project Structure

```
quantum-computing-programming/
├── examples/              # Runnable quantum circuit scripts
│   ├── bell_state.py
│   ├── deutsch_jozsa.py
│   └── grover.py
├── notebooks/             # Interactive Jupyter walkthroughs
│   ├── 01_bell_state.ipynb
│   ├── 02_deutsch_jozsa.ipynb
│   └── 03_grover.ipynb
├── requirements.txt
└── README.md
```

## Examples

| File | Description |
|------|-------------|
| `examples/bell_state.py` | Creates and measures a Bell state (quantum entanglement) |
| `examples/deutsch_jozsa.py` | Distinguishes constant vs balanced oracles in one query |
| `examples/grover.py` | Amplitude amplification to find a marked database item |
| `notebooks/01_bell_state.ipynb` | Interactive Bell state tutorial |
| `notebooks/02_deutsch_jozsa.ipynb` | Step-by-step Deutsch-Jozsa walkthrough |
| `notebooks/03_grover.ipynb` | Grover search with circuit visualization |

## Roadmap

- [x] Superposition and measurement basics
- [x] Quantum gates and circuit composition
- [x] Deutsch-Jozsa and Grover algorithms
- [ ] Variational quantum algorithms
- [ ] Running circuits on real quantum hardware

## Author

**Haseeb** — [GitHub](https://github.com/Haseebcodejourney)

## License

MIT
