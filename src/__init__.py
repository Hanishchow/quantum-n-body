"""Quantum N-Body gravitational system.

Schrödinger equation meets Newtonian gravity — wavefunctions for celestial bodies.

Features:
- Gravitational potential wells as quantum systems
- Wavefunction evolution and spreading  
- Quantum tunneling through gravitational barriers
- Probability densities for orbital states

Usage:
    from quantum_nbody import create_example
    system = create_example(n=3)
    probs = system.evolve(dt=0.1, n_steps=100)
"""

from .quantum_nbody import (
    QuantumBody,
    GravitationalWell,
    QuantumNBodySystem,
    create_example,
)

__version__ = "0.1.0"
__author__ = "Hanishchow"

__all__ = [
    "QuantumBody",
    "GravitationalWell", 
    "QuantumNBodySystem",
    "create_example",
]