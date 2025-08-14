# utils/dimensional_validator.py
"""
Module for validating dimensional consistency in physics equations.

This module defines the DimensionalValidator class, which checks if the units
in a given equation are dimensionally consistent, providing an explanation.
It maps common units to fundamental dimensions (Mass, Length, Time, Current, Temperature, Moles).
"""

class DimensionalValidator:
    """
    Checks dimensional consistency of physics equations.
    """

    def __init__(self):
        """
        Initializes the validator with a mapping of common units to their fundamental dimensions.
        Dimensions are represented as a dictionary: { 'M': power, 'L': power, 'T': power, 'I': power, 'K': power, 'N': power }
        where M=Mass, L=Length, T=Time, I=Electric Current, K=Temperature, N=Amount of Substance (Moles).
        """
        self.unit_dimensions = {
            # Base SI Units
            'kg': {'M': 1},
            'g': {'M': 1}, # Assuming g is also mass, will convert to kg internally if needed for consistency
            'm': {'L': 1},
            'cm': {'L': 1},
            's': {'T': 1},
            'a': {'I': 1}, # Ampere
            'k': {'K': 1}, # Kelvin
            'mol': {'N': 1}, # Mole

            # Derived SI Units (common ones)
            'n': {'M': 1, 'L': 1, 'T': -2}, # Newton (Force): kg * m / s^2
            'j': {'M': 1, 'L': 2, 'T': -2}, # Joule (Energy/Work): kg * m^2 / s^2 or N * m
            'w': {'M': 1, 'L': 2, 'T': -3}, # Watt (Power): J/s
            'pa': {'M': 1, 'L': -1, 'T': -2}, # Pascal (Pressure): N/m^2
            'c': {'I': 1, 'T': 1}, # Coulomb (Charge): A * s
            'v': {'M': 1, 'L': 2, 'T': -3, 'I': -1}, # Volt (Electric Potential): J/C
            't': {'M': 1, 'I': -1, 'T': -2}, # Tesla (Magnetic Field): N / (A * m) or V s / m^2
            'hz': {'T': -1}, # Hertz (Frequency)
            'm/s': {'L': 1, 'T': -1}, # Velocity
            'm/s^2': {'L': 1, 'T': -2}, # Acceleration
            'n/c': {'M': 1, 'L': 1, 'T': -3, 'I': -1}, # Electric Field: N/C
            'j/kgc': {'L': 2, 'T': -2, 'K': -1}, # Specific Heat Capacity: J / (kg * K)
            'j/kg': {'L': 2, 'T': -2}, # Latent Heat: J / kg
            'pa.m^3': {'M': 1, 'L': 2, 'T': -2}, # PV (Pressure * Volume)
            'mol.k': {'N': 1, 'K': 1}, # nT (Moles * Temperature)
            'j/molk': {'M': 1, 'L': 2, 'T': -2, 'N': -1, 'K': -1} # Ideal Gas Constant (R)
        }

    def _get_dimensions(self, unit: str) -> dict:
        """
        Returns the fundamental dimensions for a given unit.
        Returns an empty dict if the unit is dimensionless or unknown.
        """
        unit = unit.lower().strip()
        return self.unit_dimensions.get(unit, {})

    def _combine_dimensions(self, dim1: dict, dim2: dict, operation: str) -> dict:
        """
        Combines two sets of dimensions based on the operation (multiply or divide).
        """
        combined = {}
        all_keys = set(dim1.keys()).union(set(dim2.keys()))

        for key in all_keys:
            val1 = dim1.get(key, 0)
            val2 = dim2.get(key, 0)
            if operation == 'multiply':
                combined[key] = val1 + val2
            elif operation == 'divide':
                combined[key] = val1 - val2
            else:
                raise ValueError("Unsupported dimension operation.")
        
        # Remove dimensions with zero power
        return {k: v for k, v in combined.items() if v != 0}

    def _format_dimensions(self, dimensions: dict) -> str:
        """Formats a dimension dictionary into a readable string."""
        if not dimensions:
            return "Dimensionless"
        
        sorted_keys = sorted(dimensions.keys())
        parts = []
        for key in sorted_keys:
            power = dimensions[key]
            if power == 1:
                parts.append(key)
            elif power != 0:
                parts.append(f"{key}^{power}")
        return " ".join(parts)

    def validate_force_equation(self, mass_unit: str, accel_unit: str, force_unit: str) -> tuple[bool, str]:
        """Validates dimensional consistency for F = ma."""
        m_dim = self._get_dimensions(mass_unit)
        a_dim = self._get_dimensions(accel_unit)
        f_dim = self._get_dimensions(force_unit)

        # Dimension of ma: M * (L T^-2) = M L T^-2
        ma_dim = self._combine_dimensions(m_dim, a_dim, 'multiply')

        is_consistent = (ma_dim == f_dim)
        explanation = f"Equation: F = ma\n" \
                      f"Dimensions of Force (F): {self._format_dimensions(f_dim)}\n" \
                      f"Dimensions of Mass * Acceleration (ma): {self._format_dimensions(ma_dim)}\n"
        if is_consistent:
            explanation += "Result: Dimensions are consistent."
        else:
            explanation += "Result: Dimensions are INCONSISTENT."
        return is_consistent, explanation

    def validate_kinetic_energy_equation(self, mass_unit: str, velocity_unit: str, energy_unit: str) -> tuple[bool, str]:
        """Validates dimensional consistency for KE = 0.5 * m * v^2."""
        m_dim = self._get_dimensions(mass_unit)
        v_dim = self._get_dimensions(velocity_unit)
        e_dim = self._get_dimensions(energy_unit)

        # Dimension of mv^2: M * (L T^-1)^2 = M L^2 T^-2
        # Constant 0.5 is dimensionless
        mv2_dim = self._combine_dimensions(m_dim, self._combine_dimensions(v_dim, v_dim, 'multiply'), 'multiply')

        is_consistent = (mv2_dim == e_dim)
        explanation = f"Equation: KE = 0.5 * m * v^2\n" \
                      f"Dimensions of Kinetic Energy (KE): {self._format_dimensions(e_dim)}\n" \
                      f"Dimensions of Mass * Velocity^2 (mv^2): {self._format_dimensions(mv2_dim)}\n"
        if is_consistent:
            explanation += "Result: Dimensions are consistent."
        else:
            explanation += "Result: Dimensions are INCONSISTENT."
        return is_consistent, explanation

    def validate_work_equation(self, force_unit: str, distance_unit: str, work_unit: str) -> tuple[bool, str]:
        """Validates dimensional consistency for W = F * d."""
        f_dim = self._get_dimensions(force_unit)
        d_dim = self._get_dimensions(distance_unit)
        w_dim = self._get_dimensions(work_unit)

        # Dimension of Fd: (M L T^-2) * L = M L^2 T^-2
        fd_dim = self._combine_dimensions(f_dim, d_dim, 'multiply')

        is_consistent = (fd_dim == w_dim)
        explanation = f"Equation: W = F * d\n" \
                      f"Dimensions of Work (W): {self._format_dimensions(w_dim)}\n" \
                      f"Dimensions of Force * Distance (Fd): {self._format_dimensions(fd_dim)}\n"
        if is_consistent:
            explanation += "Result: Dimensions are consistent."
        else:
            explanation += "Result: Dimensions are INCONSISTENT."
        return is_consistent, explanation

    def validate_coulombs_law_equation(self, q_unit: str, r_unit: str, force_unit: str) -> tuple[bool, str]:
        """Validates dimensional consistency for F = k * q1 * q2 / r^2."""
        q_dim = self._get_dimensions(q_unit)
        r_dim = self._get_dimensions(r_unit)
        f_dim = self._get_dimensions(force_unit)
        k_dim = {'M': 1, 'L': 3, 'T': -4, 'I': -2} # k = 1/(4πε₀), dimensions are [M L^3 T^-4 I^-2]

        # Dimension of (k * q^2 / r^2): (M L^3 T^-4 I^-2) * (I T)^2 / L^2 = M L^3 T^-4 I^-2 * I^2 T^2 / L^2
        # = M L^(3-2) T^(-4+2) I^(-2+2) = M L T^-2
        
        q2_dim = self._combine_dimensions(q_dim, q_dim, 'multiply')
        numerator_dim = self._combine_dimensions(k_dim, q2_dim, 'multiply')
        r2_dim = self._combine_dimensions(r_dim, r_dim, 'multiply')
        
        calculated_f_dim = self._combine_dimensions(numerator_dim, r2_dim, 'divide')

        is_consistent = (calculated_f_dim == f_dim)
        explanation = f"Equation: F = k * q1 * q2 / r^2\n" \
                      f"Dimensions of Force (F): {self._format_dimensions(f_dim)}\n" \
                      f"Dimensions of (k * q^2 / r^2): {self._format_dimensions(calculated_f_dim)}\n"
        if is_consistent:
            explanation += "Result: Dimensions are consistent."
        else:
            explanation += "Result: Dimensions are INCONSISTENT."
        return is_consistent, explanation

    def validate_ideal_gas_law_equation(self, p_unit: str, v_unit: str, n_unit: str, t_unit: str) -> tuple[bool, str]:
        """Validates dimensional consistency for PV = nRT."""
        p_dim = self._get_dimensions(p_unit)
        v_dim = self._get_dimensions(v_unit)
        n_dim = self._get_dimensions(n_unit)
        t_dim = self._get_dimensions(t_unit)
        r_dim = {'M': 1, 'L': 2, 'T': -2, 'N': -1, 'K': -1} # Ideal Gas Constant R: J/(mol·K) = (M L^2 T^-2) / (N K)

        # Dimension of PV: (M L^-1 T^-2) * L^3 = M L^2 T^-2
        pv_dim = self._combine_dimensions(p_dim, v_dim, 'multiply')

        # Dimension of nRT: N * (M L^2 T^-2 N^-1 K^-1) * K = M L^2 T^-2
        nrt_dim = self._combine_dimensions(n_dim, r_dim, 'multiply')
        nrt_dim = self._combine_dimensions(nrt_dim, t_dim, 'multiply')

        is_consistent = (pv_dim == nrt_dim)
        explanation = f"Equation: PV = nRT\n" \
                      f"Dimensions of PV: {self._format_dimensions(pv_dim)}\n" \
                      f"Dimensions of nRT: {self._format_dimensions(nrt_dim)}\n"
        if is_consistent:
            explanation += "Result: Dimensions are consistent."
        else:
            explanation += "Result: Dimensions are INCONSISTENT."
        return is_consistent, explanation

