# tests/test_electromagnetism.py
"""
Unit tests for the ElectromagnetismSolver module.
"""

import unittest
from decimal import Decimal, getcontext
import sys
import os
import math

# Adjust path to path to import from parent directory
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from physics_calculators.electromagnetism import ElectromagnetismSolver

# Set precision for Decimal calculations for consistent testing
getcontext().prec = 10

class TestElectromagnetismSolver(unittest.TestCase):
    """
    Test cases for ElectromagnetismSolver.
    """

    def setUp(self):
        """Set up for each test method."""
        self.solver = ElectromagnetismSolver()

    # --- Tests for coulombs_law ---
    def test_coulombs_law_repulsive_force(self):
        """Test Coulomb's Law for repulsive force (positive charges)."""
        # F = k * (1e-6 * 1e-6) / (0.1)^2 = 8.98755e9 * 1e-12 / 0.01 = 8.98755e-3 / 0.01 = 0.898755 N
        q1 = Decimal('1e-6') # 1 microcoulomb
        q2 = Decimal('1e-6') # 1 microcoulomb
        r = Decimal('0.1') # 10 cm
        result, _ = self.solver.coulombs_law(q1, q2, r)
        self.assertEqual(result, "Electrostatic Force: 0.898755 N (Repulsive)")

    def test_coulombs_law_attractive_force(self):
        """Test Coulomb's Law for attractive force (opposite charges)."""
        # F = k * |-1e-6 * 1e-6| / (0.1)^2 = 0.898755 N
        q1 = Decimal('-1e-6')
        q2 = Decimal('1e-6')
        r = Decimal('0.1')
        result, _ = self.solver.coulombs_law(q1, q2, r)
        self.assertEqual(result, "Electrostatic Force: 0.898755 N (Attractive)")

    def test_coulombs_law_zero_charge(self):
        """Test Coulomb's Law with one zero charge."""
        q1 = Decimal('0')
        q2 = Decimal('1e-6')
        r = Decimal('0.1')
        result, _ = self.solver.coulombs_law(q1, q2, r)
        self.assertEqual(result, "Electrostatic Force: 0.000000 N (Zero force)")

    def test_coulombs_law_zero_distance_raises_error(self):
        """Test Coulomb's Law with zero distance raises ValueError."""
        with self.assertRaises(ValueError):
            self.solver.coulombs_law(Decimal('1e-6'), Decimal('1e-6'), Decimal('0'))

    def test_coulombs_law_negative_distance_raises_error(self):
        """Test Coulomb's Law with negative distance raises ValueError."""
        with self.assertRaises(ValueError):
            self.solver.coulombs_law(Decimal('1e-6'), Decimal('1e-6'), Decimal('-0.1'))

    # --- Tests for electric_field_point_charge ---
    def test_electric_field_point_charge_basic(self):
        """Test electric field due to a point charge."""
        # E = k * |1e-9| / (0.01)^2 = 8.98755e9 * 1e-9 / 1e-4 = 8.98755 / 1e-4 = 89875.5 N/C
        q = Decimal('1e-9') # 1 nanocoulomb
        r = Decimal('0.01') # 1 cm
        result, _ = self.solver.electric_field_point_charge(q, r)
        self.assertEqual(result, "Electric Field Magnitude: 89875.500000 N/C")

    def test_electric_field_point_charge_zero_charge(self):
        """Test electric field with zero charge."""
        q = Decimal('0')
        r = Decimal('0.01')
        result, _ = self.solver.electric_field_point_charge(q, r)
        self.assertEqual(result, "Electric Field Magnitude: 0.000000 N/C")

    def test_electric_field_point_charge_zero_distance_raises_error(self):
        """Test electric field with zero distance raises ValueError."""
        with self.assertRaises(ValueError):
            self.solver.electric_field_point_charge(Decimal('1e-9'), Decimal('0'))

    # --- Tests for magnetic_field_long_wire ---
    def test_magnetic_field_long_wire_basic(self):
        """Test magnetic field due to a long straight wire."""
        # B = (mu_0 * I) / (2 * pi * r)
        # I = 1 A, r = 1 m
        # B = (4 * pi * 10^-7 * 1) / (2 * pi * 1) = 2 * 10^-7 T
        current = Decimal('1') # 1 Ampere
        distance = Decimal('1') # 1 meter
        result, _ = self.solver.magnetic_field_long_wire(current, distance)
        expected_b = Decimal('2.000000e-7') # 2e-7
        self.assertEqual(result, f"Magnetic Field Magnitude: {expected_b} T")

    def test_magnetic_field_long_wire_different_values(self):
        """Test magnetic field with different current and distance."""
        # I = 5 A, r = 0.05 m (5 cm)
        # B = (4 * pi * 10^-7 * 5) / (2 * pi * 0.05) = (20 * pi * 10^-7) / (0.1 * pi) = 200 * 10^-7 = 2e-5 T
        current = Decimal('5')
        distance = Decimal('0.05')
        result, _ = self.solver.magnetic_field_long_wire(current, distance)
        expected_b = Decimal('2.000000e-5') # 2e-5
        self.assertEqual(result, f"Magnetic Field Magnitude: {expected_b} T")

    def test_magnetic_field_long_wire_zero_current(self):
        """Test magnetic field with zero current."""
        current = Decimal('0')
        distance = Decimal('0.1')
        result, _ = self.solver.magnetic_field_long_wire(current, distance)
        self.assertEqual(result, "Magnetic Field Magnitude: 0.000000e-9 T") # Should be 0

    def test_magnetic_field_long_wire_zero_distance_raises_error(self):
        """Test magnetic field with zero distance raises ValueError."""
        with self.assertRaises(ValueError):
            self.solver.magnetic_field_long_wire(Decimal('1'), Decimal('0'))


if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)

