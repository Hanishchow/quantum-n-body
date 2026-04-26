# Quantum N-Body System

**Schrödinger meets Newton.** This project explores quantum mechanics applied to gravitational systems — simulating wavefunctions, probability distributions, and quantum tunneling in celestial mechanics.

## The Concept

Classical gravitation treats bodies as point particles. Quantum mechanics describes everything as wavefunctions with probability distributions. What happens when we combine them?

- Bodies have wavefunctions ψ that spread over time
- Orbital states become quantum eigenstates in gravitational potential wells  
- Tunneling provides escape probability (quantum escape from gravitational binding)
- Uncertainty applies to position/momentum of celestial objects

This is **exploratory physics** — not claiming quantum effects areobservable at astronomical scales, but mathematically modeling the analogy.

## Features

- **Gravitational Schrödinger equation** — solve ψ where V(x) = -GMm/r
- **Wavefunction evolution** — quantum spreading over time
- **Tunneling probability** — escape through potential barriers
- **Probability densities** — where is the planet most likely to be?

## Quick Start

```python
from quantum_nbody import create_example

# Create a 3-body quantum system
system = create_example(n=3)

# Evolve the quantum system
probs = system.evolve(dt=0.1, n_steps=100)

# Check tunneling probability
body = system.bodies[0]
T = system.tunneling_probability(body, barrier_width=1.0, barrier_height=10.0)
print(f"Escape probability: {T:.2e}")
```

## Physics

### Schrödinger with Gravitational Potential

$$-\frac{\hbar^2}{2m} \nabla^2\psi + V(r)\psi = E\psi$$

where $V(r) = -\frac{GMm}{r}$ is the gravitational potential.

### Quantum Spreading

$$\Delta x(t) \approx \Delta x(0) \sqrt{1 + \left(\frac{\hbar t}{2m\Delta x(0)}\right)^2}$$

### Tunneling Probability

$$T \approx \exp\left(-2a\sqrt{2m(V_0 - E)}\big/\hbar\right)$$

## References

- Schrödinger equation: https://en.wikipedia.org/wiki/Sch%C3%B6dinger_equation
- WKB approximation: https://en.wikipedia.org/wiki/WKB_approximation
- Quantum tunneling: https://en.wikipedia.org/wiki/Quantum_tunnelling

## License

MIT — see LICENSE file.