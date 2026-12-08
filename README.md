# Quantum Key Lab

A dependency-free Python simulation of the BB84 quantum key distribution protocol. Alice prepares one of four single-qubit states in the Z or X basis; Bob independently measures in a randomly selected basis. Matching-basis rounds are sifted and a sample is used to estimate the quantum bit error rate (QBER).

## Run

```bash
python3 bb84.py --seed 42
python3 bb84.py --seed 42 --noise 0.10
```

## Tests

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m pytest -q
```

GitHub Actions runs the tests on pushes and pull requests. The simulation is educational: it uses ideal measurement probabilities and independent bit flips. It omits authenticated classical communication, error correction, privacy amplification, and a physical quantum device. It does not export or store key material.

## Security and responsible use

Do not treat this simplified simulation as a production cryptographic implementation. Never use it to protect real secrets. See [SECURITY.md](SECURITY.md) for vulnerability reporting.
