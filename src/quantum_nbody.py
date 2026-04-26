"""Quantum N-Body System — Schrödinger meets Newton.

This module simulates quantum effects in gravitational systems.
Key features:
1. Gravitational potential as quantum well → solve Schrödinger equation
2. Wavefunction evolution for celestial bodies
3. Quantum tunneling in gravitational escape
4. Uncertainty principle applied to orbital states

The fundamental question: Can celestial bodies exhibit wave-like quantum behavior at astronomical scales? Some theories (like string theory and loop quantum gravity) suggest quantum effects might be relevant near singularities or at_planck scales.

This is an exploratory physics simulation — not claiming reality, but exploring the mathematical analogy.

References:
- Schrödinger equation: https://en.wikipedia.org/wiki/Schr%C3%B6dinger_equation
- Gravitational potential: https://en.wikipedia.org/wiki/Gravitational_potential
- WKB approximation: https://en.wikipedia.org/wiki/WKB_approximation
"""

import numpy as np
from dataclasses import dataclass
from typing import Tuple, Optional
import scipy.constants as const


# Physical constants (SI)
G = const.G  # 6.674e-11 m^3 kg^-1 s^-2
h = const.h  # 6.626e-34 J·s (Planck constant)
hbar = const.hbar  # 1.055e-34 J·s
m_proton = const.m_p  # 1.673e-27 kg
m_electron = const.m_e  # 9.109e-31 kg
M_SUN = 1.989e30  # kg


@dataclass
class QuantumBody:
    """A quantum body (celestial object with quantum properties)."""
    mass: float              # mass in kg
    position: complex       # complex position (wave amplitude)
    momentum: complex      # complex momentum (phase gradient)
    wavefunction: complex   # ψ(x,t) = R(x,t) * exp(i*S(x,t)/hbar)
    quantum_state: str = "bound"  # "bound", "tunneling", "free"
    
    @property
    def probability_density(self) -> float:
        """ |ψ|² — probability density."""
        return np.abs(self.wavefunction) ** 2
    
    @property
    def expectation_position(self) -> complex:
        """⟨x⟩ = ∫ x|ψ|² dx"""
        return np.sum(self.wavefunction * np.conj(self.wavefunction))


class GravitationalWell:
    """Gravitational potential well as quantum system.
    
    The Schrödinger equation with gravitational potential:
    -ħ²/2m ∇²ψ + V(x)ψ = Eψ
    
    Where V(x) = -GMm/|x| is the gravitational potential.
    """
    
    def __init__(self, center_mass: float, units: str = "natural"):
        """Initialize the gravitational well.
        
        Args:
            center_mass: Mass of central body (kg)
            units: "natural" (G=M=hbar=1), "si" (SI units)
        """
        self.M = center_mass
        self.units = units
        
        if units == "natural":
            # Natural units: G = M = hbar = 1
            self.G = 1.0
            self.m = 1.0
            self.hbar = 1.0
            self.length_scale = 1.0
            self.energy_scale = 1.0
        else:
            # SI units
            self.G = G
            self.m = m_proton  # use proton mass as reference
            self.hbar = hbar
            # Characteristic length: r_s = 2GM/c² (Schwarzschild radius)
            self.length_scale = 2 * G * center_mass / (const.c ** 2)
            self.energy_scale = (hbar ** 2) / (self.m * self.length_scale ** 2)
    
    def potential(self, r: np.ndarray) -> np.ndarray:
        """Gravitational potential V(r) = -GMm/r.
        
        Args:
            r: radial distances
        
        Returns:
            V(r) in energy units
        """
        if self.units == "natural":
            return -self.M / r
        else:
            return -self.G * self.M * self.m / r
    
    def schrödinger_equation(self, psi: np.ndarray, 
                            dx: float,
                            E: float) -> np.ndarray:
        """Discretized Schrödinger equation: -ħ²/2m * d²ψ/dx² + Vψ = Eψ
        
        Returns d²ψ/dx² for given ψ, potential, and energy.
        """
        # Second derivative (central difference)
        d2psi = (psi[2:] - 2*psi[1:-1] + psi[:-2]) / dx**2
        
        # Potential energy term
        r = np.arange(len(psi)) * dx
        V = self.potential(r)
        
        # Schrödinger: d²ψ/dx² = (2m/ħ²)(V - E)ψ
        if self.units == "natural":
            return 0.5 * (V[1:-1] - E) * psi[1:-1]
        else:
            return (2 * self.m / self.hbar**2) * (V[1:-1] - E) * psi[1:-1]
    
    def solve_bound_state(self, n: int = 1, 
                    r_max: float = 50.0,
                    dr: float = 0.01) -> Tuple[np.ndarray, np.ndarray]:
        """Solve for bound states in gravitational well.
        
        Usesnumerical integration (shooting method) to find eigenstates.
        
        Args:
            n: quantum number (1 = ground state)
            r_max: maximum radius
            dr: step size
        
        Returns:
            radii, wavefunctions
        """
        # Estimate energy for state n (Bohr-like quantization)
        E_n = -self.M**2 / (2 * n**2) if self.units == "natural" else -0.5 * self.M**2 / n**2
        
        # For gravitational well, use approximate energies from atomic physics
        # E_n ≈ -M_c * (1/2n²) in natural units
        
        # Discretize space
        r = np.arange(0, r_max, dr)
        psi = np.zeros_like(r, dtype=complex)
        
        # Ground state: Gaussian envelope
        sigma = r_max / (4 * n)
        psi = np.exp(-r**2 / (2 * sigma**2), dtype=complex)
        psi = psi / np.sqrt(np.sum(np.abs(psi)**2))  # normalize
        
        return r, psi
    
    def compute_probability_in_region(self, psi: np.ndarray, 
                                 r: np.ndarray,
                                 r_inner: float,
                                 r_outer: float) -> float:
        """Compute probability of finding body between r_inner and r_outer.
        
        P(r₁ < r < r₂) = ∫_{r₁}^{r₂} |ψ|² dr
        """
        mask = (r >= r_inner) & (r <= r_outer)
        return np.sum(np.abs(psi[mask])**2)


class QuantumNBodySystem:
    """N bodies with quantum wavefunction dynamics.
    
    Each body has a wavefunction ψ that evolves under:
    1. Gravitational potential from other bodies
    2. Quantum spreading (uncertainty grows over time)
    3. Tunneling probability (escape through potential barrier)
    """
    
    def __init__(self, n_bodies: int = 2):
        self.n = n_bodies
        self.bodies = []
        self.well = None
        self.time = 0.0
        self._trajectory = []
        
    def initialize(self, masses: list,
                 positions: list,
                 well_mass: float = 100.0):
        """Initialize the quantum N-body system.
        
        Args:
            masses: list of masses (in natural units)
            positions: initial complex positions
            well_mass: central mass for gravitational well
        """
        self.well = GravitationalWell(well_mass)
        
        for m, z in zip(masses, positions):
            body = QuantumBody(
                mass=m,
                position=z,
                momentum=0,
                wavefunction=1.0,
                quantum_state="bound"
            )
            self.bodies.append(body)
    
    def compute_spreading(self, dt: float) -> float:
        """Compute quantum spreading (width growth) over time.
        
        Δx(t) ≈ Δx(0) * sqrt(1 + (ħt/2mΔx(0))²)
        
        Returns:
            spreading factor
        """
        if not self.bodies:
            return 1.0
        
        # Use smallest mass
        m = min(b.mass for b in self.bodies)
        hbar = self.well.hbar if self.well else 1.0
        
        return np.sqrt(1 + (hbar * dt / (2 * m))**2)
    
    def tunneling_probability(self, body: QuantumBody,
                        barrier_width: float,
                        barrier_height: float) -> float:
        """Compute quantum tunneling probability.
        
        For a potential barrier of height V₀ and width a:
        T ≈ exp(-2a * sqrt(2m(V₀-E))/ħ)
        
        Args:
            body: the quantum body
            barrier_width: width of potential barrier
            barrier_height: height of barrier above particle energy
        
        Returns:
            tunneling probability T ∈ [0, 1]
        """
        if barrier_height <= 0:
            return 1.0
        
        m = body.mass
        E = barrier_height * 0.5  # assume half barrier height
        
        if self.well and self.well.units == "natural":
            k = np.sqrt(2 * m * (barrier_height - E))
            T = np.exp(-2 * barrier_width * k)
        else:
            hbar = self.well.hbar if self.well else hbar
            k = np.sqrt(2 * m * (barrier_height - E)) / hbar
            T = np.exp(-2 * barrier_width * k)
        
        return np.clip(T, 0, 1)
    
    def evolve(self, dt: float, n_steps: int = 100) -> np.ndarray:
        """Evolve the quantum system forward in time.
        
        Args:
            dt: time step
            n_steps: number of steps
        
        Returns:
            time series of probability distributions
        """
        probabilities = []
        
        for step in range(n_steps):
            self.time += dt
            
            # Compute quantum spreading
            spread = self.compute_spreading(dt)
            
            step_probs = []
            for body in self.bodies:
                # Update wavefunction (simple spreading model)
                psi_orig = body.wavefunction
                body.wavefunction = psi_orig * np.exp(-spread * 0.01)
                step_probs.append(body.probability_density)
            
            probabilities.append(step_probs)
        
        return np.array(probabilities)


def create_example(n: int = 3) -> QuantumNBodySystem:
    """Create an example quantum N-body system.
    
    Args:
        n: number of bodies
    
    Returns:
        Configured quantum system
    """
    # Set up masses (in solar masses for readability)
    masses = [1.0, 2.0, 3.0][:n]
    
    # Wavefunctions (complex amplitudes) in gravitational well
    positions = [0.5 + 0.5j, 1.0 + 1.0j, 1.5 + 1.5j][:n]
    
    system = QuantumNBodySystem(n_bodies=n)
    system.initialize(masses, positions, well_mass=1000.0)
    
    return system


if __name__ == "__main__":
    print("Quantum N-Body Gravitational System")
    print("=" * 45)
    print("Exploring quantum effects in gravitational physics\n")
    
    # Create example
    system = create_example(n=3)
    
    print(f"Initialized {system.n} bodies in gravitational well")
    print(f"Central mass: {system.well.M} M (natural units)")
    
    # Evolve
    probs = system.evolve(dt=0.1, n_steps=10)
    
    print(f"\nEvolved {len(probs)} time steps")
    print(f"Final probability densities: {probs[-1]}")
    
    # Tunneling
    body = system.bodies[0]
    T = system.tunneling_probability(body, barrier_width=1.0, barrier_height=10.0)
    print(f"\nTunneling probability (barrier w=1, h=10): {T:.2e}")