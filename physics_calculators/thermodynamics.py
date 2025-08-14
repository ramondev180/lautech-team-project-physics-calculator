# physics_calculators/thermodynamics.py
"""
Module for solving thermodynamics problems including heat transfer and gas laws.

This module defines the ThermodynamicsSolver class, which provides methods to
calculate various quantities in thermodynamics, along with step-by-step derivations.
"""

from decimal import Decimal, InvalidOperation, getcontext

# Set precision for Decimal calculations
getcontext().prec = 10

class ThermodynamicsSolver:
    """
    Solves problems related to heat transfer and gas laws.
    """

    # Ideal Gas Constant (J/(mol·K))
    R_IDEAL_GAS = Decimal('8.314462618')

    def heat_transfer_temp_change(self, mass: Decimal, specific_heat: Decimal, delta_t: Decimal) -> tuple[str, str]:
        """
        Calculates heat transfer (Q = mcΔT) when there is a temperature change.

        Args:
            mass (Decimal): Mass of the substance (kg). Must be non-negative.
            specific_heat (Decimal): Specific heat capacity of the substance (J/kg°C). Must be non-negative.
            delta_t (Decimal): Change in temperature (°C).

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If mass or specific_heat is negative.
        """
        if mass < 0:
            raise ValueError("Mass cannot be negative.")
        if specific_heat < 0:
            raise ValueError("Specific heat capacity cannot be negative.")
        try:
            heat_transferred = mass * specific_heat * delta_t
            
            derivation = f"Using heat transfer formula: Q = mcΔT\n" \
                         f"Q = {mass} kg * {specific_heat} J/kg°C * {delta_t} °C\n" \
                         f"Q = {heat_transferred.quantize(Decimal('0.00'))} J"
            
            return f"Heat Transferred: {heat_transferred.quantize(Decimal('0.00'))} J", derivation
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during heat transfer calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def heat_transfer_phase_change(self, mass: Decimal, latent_heat: Decimal) -> tuple[str, str]:
        """
        Calculates heat transfer (Q = mL) during a phase change.

        Args:
            mass (Decimal): Mass of the substance (kg). Must be non-negative.
            latent_heat (Decimal): Latent heat of fusion or vaporization (J/kg). Must be non-negative.

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If mass or latent_heat is negative.
        """
        if mass < 0:
            raise ValueError("Mass cannot be negative.")
        if latent_heat < 0:
            raise ValueError("Latent heat cannot be negative.")
        try:
            heat_transferred = mass * latent_heat
            
            derivation = f"Using heat transfer formula for phase change: Q = mL\n" \
                         f"Q = {mass} kg * {latent_heat} J/kg\n" \
                         f"Q = {heat_transferred.quantize(Decimal('0.00'))} J"
            
            return f"Heat Transferred (Phase Change): {heat_transferred.quantize(Decimal('0.00'))} J", derivation
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during phase change heat transfer calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def ideal_gas_law(self, P: Decimal = None, V: Decimal = None, n: Decimal = None, T: Decimal = None) -> tuple[str, str]:
        """
        Solves for an unknown in the Ideal Gas Law (PV = nRT).
        Requires exactly 3 known variables out of P, V, n, T.

        Args:
            P (Decimal): Pressure (Pa).
            V (Decimal): Volume (m^3).
            n (Decimal): Moles (mol).
            T (Decimal): Temperature (K).

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If an invalid number of known variables is provided, or if division by zero occurs.
        """
        known_vars = {'P': P, 'V': V, 'n': n, 'T': T}
        known_count = sum(1 for val in known_vars.values() if val is not None)
        unknown_var = next((key for key, val in known_vars.items() if val is None), None)

        if known_count != 3:
            raise ValueError("Please provide exactly 3 known variables to solve for one unknown in PV=nRT.")
        if unknown_var is None:
            raise ValueError("All variables are known. There is no unknown to solve for.")

        P_val, V_val, n_val, T_val = P, V, n, T
        result = Decimal('0')
        derivation = ""

        try:
            if unknown_var == 'P':
                if V_val == 0: raise ValueError("Volume cannot be zero when solving for pressure.")
                result = (n_val * self.R_IDEAL_GAS * T_val) / V_val
                derivation = f"Using Ideal Gas Law: PV = nRT => P = nRT / V\nP = ({n_val} mol * {self.R_IDEAL_GAS} J/(mol·K) * {T_val} K) / {V_val} m^3\nP = {n_val * self.R_IDEAL_GAS * T_val} / {V_val}\nP = {result.quantize(Decimal('0.00'))} Pa"
            elif unknown_var == 'V':
                if P_val == 0: raise ValueError("Pressure cannot be zero when solving for volume.")
                result = (n_val * self.R_IDEAL_GAS * T_val) / P_val
                derivation = f"Using Ideal Gas Law: PV = nRT => V = nRT / P\nV = ({n_val} mol * {self.R_IDEAL_GAS} J/(mol·K) * {T_val} K) / {P_val} Pa\nV = {n_val * self.R_IDEAL_GAS * T_val} / {P_val}\nV = {result.quantize(Decimal('0.00'))} m^3"
            elif unknown_var == 'n':
                if T_val == 0: raise ValueError("Temperature cannot be zero when solving for moles.")
                result = (P_val * V_val) / (self.R_IDEAL_GAS * T_val)
                derivation = f"Using Ideal Gas Law: PV = nRT => n = PV / RT\nn = ({P_val} Pa * {V_val} m^3) / ({self.R_IDEAL_GAS} J/(mol·K) * {T_val} K)\nn = {P_val * V_val} / ({self.R_IDEAL_GAS * T_val})\nn = {result.quantize(Decimal('0.00'))} mol"
            elif unknown_var == 'T':
                if n_val == 0: raise ValueError("Moles cannot be zero when solving for temperature.")
                result = (P_val * V_val) / (n_val * self.R_IDEAL_GAS)
                derivation = f"Using Ideal Gas Law: PV = nRT => T = PV / nR\nT = ({P_val} Pa * {V_val} m^3) / ({n_val} mol * {self.R_IDEAL_GAS} J/(mol·K))\nT = {P_val * V_val} / ({n_val * self.R_IDEAL_GAS})\nT = {result.quantize(Decimal('0.00'))} K"
            else:
                raise ValueError("Could not determine unknown variable or suitable equation.")

            return f"The unknown {unknown_var} is {result.quantize(Decimal('0.00'))}", derivation

        except InvalidOperation:
            raise ValueError("Invalid numeric operation during Ideal Gas Law calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def boyles_law(self, P1: Decimal, V1: Decimal, P2: Decimal = None, V2: Decimal = None) -> tuple[str, str]:
        """
        Solves problems using Boyle's Law (P1V1 = P2V2).
        Requires 3 known variables out of P1, V1, P2, V2.

        Args:
            P1 (Decimal): Initial Pressure.
            V1 (Decimal): Initial Volume.
            P2 (Decimal, optional): Final Pressure.
            V2 (Decimal, optional): Final Volume.

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If an invalid number of known variables, or division by zero.
        """
        known_count = sum(1 for val in [P1, V1, P2, V2] if val is not None)
        if known_count != 3:
            raise ValueError("Please provide exactly 3 known variables for Boyle's Law.")
        
        unknown_var = None
        if P2 is None: unknown_var = 'P2'
        elif V2 is None: unknown_var = 'V2'
        
        result = Decimal('0')
        derivation = ""

        try:
            if unknown_var == 'P2':
                if V2 == 0: raise ValueError("Final Volume (V2) cannot be zero when solving for P2.")
                result = (P1 * V1) / V2
                derivation = f"Using Boyle's Law: P1V1 = P2V2 => P2 = P1V1 / V2\nP2 = ({P1} * {V1}) / {V2}\nP2 = {P1 * V1} / {V2}\nP2 = {result.quantize(Decimal('0.00'))}"
            elif unknown_var == 'V2':
                if P2 == 0: raise ValueError("Final Pressure (P2) cannot be zero when solving for V2.")
                result = (P1 * V1) / P2
                derivation = f"Using Boyle's Law: P1V1 = P2V2 => V2 = P1V1 / P2\nV2 = ({P1} * {V1}) / {P2}\nV2 = {P1 * V1} / {P2}\nV2 = {result.quantize(Decimal('0.00'))}"
            else:
                raise ValueError("Could not determine unknown variable or suitable equation.")

            return f"The unknown {unknown_var} is {result.quantize(Decimal('0.00'))}", derivation
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during Boyle's Law calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def charles_law(self, V1: Decimal, T1: Decimal, V2: Decimal = None, T2: Decimal = None) -> tuple[str, str]:
        """
        Solves problems using Charles's Law (V1/T1 = V2/T2).
        Requires 3 known variables out of V1, T1, V2, T2.

        Args:
            V1 (Decimal): Initial Volume.
            T1 (Decimal): Initial Temperature (K). Must be positive.
            V2 (Decimal, optional): Final Volume.
            T2 (Decimal, optional): Final Temperature (K).

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If an invalid number of known variables, or division by zero, or non-positive temperature.
        """
        known_count = sum(1 for val in [V1, T1, V2, T2] if val is not None)
        if known_count != 3:
            raise ValueError("Please provide exactly 3 known variables for Charles's Law.")
        if T1 <= 0:
            raise ValueError("Initial Temperature (T1) must be positive (in Kelvin).")
        if T2 is not None and T2 <= 0:
            raise ValueError("Final Temperature (T2) must be positive (in Kelvin).")
        
        unknown_var = None
        if V2 is None: unknown_var = 'V2'
        elif T2 is None: unknown_var = 'T2'
        
        result = Decimal('0')
        derivation = ""

        try:
            if unknown_var == 'V2':
                result = (V1 * T2) / T1
                derivation = f"Using Charles's Law: V1/T1 = V2/T2 => V2 = V1 * T2 / T1\nV2 = ({V1} * {T2}) / {T1}\nV2 = {result.quantize(Decimal('0.00'))}"
            elif unknown_var == 'T2':
                if V1 == 0: raise ValueError("Initial Volume (V1) cannot be zero when solving for T2.")
                result = (T1 * V2) / V1
                derivation = f"Using Charles's Law: V1/T1 = V2/T2 => T2 = T1 * V2 / V1\nT2 = ({T1} * {V2}) / {V1}\nT2 = {result.quantize(Decimal('0.00'))}"
            else:
                raise ValueError("Could not determine unknown variable or suitable equation.")

            return f"The unknown {unknown_var} is {result.quantize(Decimal('0.00'))}", derivation
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during Charles's Law calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def gay_lussacs_law(self, P1: Decimal, T1: Decimal, P2: Decimal = None, T2: Decimal = None) -> tuple[str, str]:
        """
        Solves problems using Gay-Lussac's Law (P1/T1 = P2/T2).
        Requires 3 known variables out of P1, T1, P2, T2.

        Args:
            P1 (Decimal): Initial Pressure.
            T1 (Decimal): Initial Temperature (K). Must be positive.
            P2 (Decimal, optional): Final Pressure.
            T2 (Decimal, optional): Final Temperature (K).

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If an invalid number of known variables, or division by zero, or non-positive temperature.
        """
        known_count = sum(1 for val in [P1, T1, P2, T2] if val is not None)
        if known_count != 3:
            raise ValueError("Please provide exactly 3 known variables for Gay-Lussac's Law.")
        if T1 <= 0:
            raise ValueError("Initial Temperature (T1) must be positive (in Kelvin).")
        if T2 is not None and T2 <= 0:
            raise ValueError("Final Temperature (T2) must be positive (in Kelvin).")
        
        unknown_var = None
        if P2 is None: unknown_var = 'P2'
        elif T2 is None: unknown_var = 'T2'
        
        result = Decimal('0')
        derivation = ""

        try:
            if unknown_var == 'P2':
                result = (P1 * T2) / T1
                derivation = f"Using Gay-Lussac's Law: P1/T1 = P2/T2 => P2 = P1 * T2 / T1\nP2 = ({P1} * {T2}) / {T1}\nP2 = {result.quantize(Decimal('0.00'))}"
            elif unknown_var == 'T2':
                if P1 == 0: raise ValueError("Initial Pressure (P1) cannot be zero when solving for T2.")
                result = (T1 * P2) / P1
                derivation = f"Using Gay-Lussac's Law: P1/T1 = P2/T2 => T2 = T1 * P2 / P1\nT2 = ({T1} * {P2}) / {P1}\nT2 = {result.quantize(Decimal('0.00'))}"
            else:
                raise ValueError("Could not determine unknown variable or suitable equation.")

            return f"The unknown {unknown_var} is {result.quantize(Decimal('0.00'))}", derivation
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during Gay-Lussac's Law calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")

