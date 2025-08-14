# physics_calculators/electromagnetism.py
"""
Module for solving electromagnetism problems including Coulomb's Law,
Electric Fields, and Magnetic Fields.

This module defines the ElectromagnetismSolver class, which provides methods to
calculate various quantities in electromagnetism, along with step-by-step derivations.
"""

from decimal import Decimal, InvalidOperation, getcontext
import math

# Set precision for Decimal calculations
getcontext().prec = 28

class ElectromagnetismSolver:
    """
    Solves problems related to electrostatics and magnetostatics.
    """

    # Physical constants (using Decimal for precision)
    # Coulomb's constant k = 1 / (4 * pi * epsilon_0)
    K = Decimal('8.9875517923e9') # N m^2 / C^2
    # Permeability of free space mu_0 = 4 * pi * 10^-7
    MU_0 = Decimal('1.25663706212e-6') # N/A^2 or T m / A

    def coulombs_law(self, q1: Decimal, q2: Decimal, r: Decimal) -> tuple[str, str]:
        """
        Calculates the electrostatic force between two point charges using Coulomb's Law.

        Formula: F = k * |q1 * q2| / r^2
        Where:
            F = Force (N)
            k = Coulomb's constant (approx. 8.9875 x 10^9 N m^2/C^2)
            q1, q2 = Magnitudes of charges (C)
            r = Distance between charges (m)

        Args:
            q1 (Decimal): Magnitude of charge 1 (Coulombs).
            q2 (Decimal): Magnitude of charge 2 (Coulombs).
            r (Decimal): Distance between charges (meters). Must be positive.

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If distance is zero or negative.
        """
        if r <= 0:
            raise ValueError("Distance (r) must be positive and non-zero for Coulomb's Law.")
        try:
            force_magnitude = self.K * abs(q1 * q2) / (r**2)
            
            derivation = f"Using Coulomb's Law: F = k * |q1 * q2| / r^2\n" \
                         f"Where k = {self.K} N m^2/C^2\n" \
                         f"F = {self.K} * |{q1} C * {q2} C| / ({r} m)^2\n" \
                         f"F = {self.K} * {abs(q1 * q2)} / {r**2}\n" \
                         f"F = {force_magnitude.quantize(Decimal('0.00e-9'))} N" # Quantize to scientific notation if large/small
            
            # Determine attraction/repulsion
            if (q1 > 0 and q2 > 0) or (q1 < 0 and q2 < 0):
                direction = "Repulsive"
            elif (q1 > 0 and q2 < 0) or (q1 < 0 and q2 > 0):
                direction = "Attractive"
            else:
                direction = "Zero force" # If one or both charges are zero

            return f"Electrostatic Force: {force_magnitude.quantize(Decimal('0.00e-9'))} N ({direction})", derivation
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during Coulomb's Law calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def electric_field_point_charge(self, q: Decimal, r: Decimal) -> tuple[str, str]:
        """
        Calculates the magnitude of the electric field due to a point charge.

        Formula: E = k * |q| / r^2
        Where:
            E = Electric Field magnitude (N/C or V/m)
            k = Coulomb's constant
            q = Magnitude of the point charge (C)
            r = Distance from the point charge (m)

        Args:
            q (Decimal): Magnitude of the point charge (Coulombs).
            r (Decimal): Distance from the point charge (meters). Must be positive.

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If distance is zero or negative.
        """
        if r <= 0:
            raise ValueError("Distance (r) must be positive and non-zero for electric field calculation.")
        try:
            electric_field_magnitude = self.K * abs(q) / (r**2)
            
            derivation = f"Using Electric Field formula for a point charge: E = k * |q| / r^2\n" \
                         f"Where k = {self.K} N m^2/C^2\n" \
                         f"E = {self.K} * |{q} C| / ({r} m)^2\n" \
                         f"E = {self.K} * {abs(q)} / {r**2}\n" \
                         f"E = {electric_field_magnitude.quantize(Decimal('0.00e-9'))} N/C"
            
            return f"Electric Field Magnitude: {electric_field_magnitude.quantize(Decimal('0.00e-9'))} N/C", derivation
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during electric field calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def magnetic_field_long_wire(self, current: Decimal, distance: Decimal) -> tuple[str, str]:
        """
        Calculates the magnitude of the magnetic field due to a long, straight, current-carrying wire.

        Formula: B = (mu_0 * I) / (2 * pi * r)
        Where:
            B = Magnetic Field magnitude (Tesla, T)
            mu_0 = Permeability of free space (4 * pi * 10^-7 N/A^2)
            I = Current (Amperes, A)
            r = Perpendicular distance from the wire (m)

        Args:
            current (Decimal): Current flowing through the wire (Amperes).
            distance (Decimal): Perpendicular distance from the wire (meters). Must be positive.

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If distance is zero or negative.
        """
        if distance <= 0:
            raise ValueError("Distance (r) must be positive and non-zero for magnetic field calculation.")
        try:
            # Use Decimal(math.pi) for pi
            magnetic_field_magnitude = (self.MU_0 * current) / (Decimal(2) * Decimal(math.pi) * distance)
            
            derivation = f"Using Magnetic Field formula for a long straight wire: B = (mu_0 * I) / (2 * pi * r)\n" \
                         f"Where mu_0 = {self.MU_0} T m/A\n" \
                         f"B = ({self.MU_0} * {current} A) / (2 * pi * {distance} m)\n" \
                         f"B = {self.MU_0 * current} / ({Decimal(2) * Decimal(math.pi) * distance})\n" \
                         f"B = {magnetic_field_magnitude.quantize(Decimal('0.00e-9'))} T"
            
            return f"Magnetic Field Magnitude: {magnetic_field_magnitude.quantize(Decimal('0.00e-9'))} T", derivation
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during magnetic field calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")

