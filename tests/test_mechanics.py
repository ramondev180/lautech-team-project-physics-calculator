# tests/test_mechanics.py
"""
Unit tests for the MechanicsSolver module.
"""

import unittest
from decimal import Decimal, getcontext
import sys
import os
import math

# Adjust path to import from parent directory
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from physics_calculators.mechanics import MechanicsSolver

# Set precision for Decimal calculations for consistent testing
getcontext().prec = 10

class TestMechanicsSolver(unittest.TestCase):
    """
    Test cases for MechanicsSolver.
    """

    def setUp(self):
        """Set up for each test method."""
        self.solver = MechanicsSolver()

    # --- Tests for solve_kinematics ---
    def test_solve_kinematics_solve_v(self):
        """Test solving for final velocity (v = u + at)."""
        # u=0, a=9.81, t=5 => v = 0 + 9.81*5 = 49.05
        result, _ = self.solver.solve_kinematics(u=Decimal('0'), a=Decimal('9.81'), t=Decimal('5'))
        self.assertEqual(result, "The unknown v is 49.05")

    def test_solve_kinematics_solve_s(self):
        """Test solving for displacement (s = ut + 0.5at^2)."""
        # u=0, a=9.81, t=5 => s = 0*5 + 0.5*9.81*5^2 = 0.5*9.81*25 = 122.625
        result, _ = self.solver.solve_kinematics(u=Decimal('0'), a=Decimal('9.81'), t=Decimal('5'))
        self.assertEqual(result, "The unknown s is 122.63")

    def test_solve_kinematics_solve_u(self):
        """Test solving for initial velocity (u = v - at)."""
        # v=10, a=2, t=3 => u = 10 - 2*3 = 4
        result, _ = self.solver.solve_kinematics(v=Decimal('10'), a=Decimal('2'), t=Decimal('3'))
        self.assertEqual(result, "The unknown u is 4.00")

    def test_solve_kinematics_solve_a(self):
        """Test solving for acceleration (a = (v-u)/t)."""
        # u=5, v=15, t=5 => a = (15-5)/5 = 2
        result, _ = self.solver.solve_kinematics(u=Decimal('5'), v=Decimal('15'), t=Decimal('5'))
        self.assertEqual(result, "The unknown a is 2.00")

    def test_solve_kinematics_insufficient_knowns_raises_error(self):
        """Test kinematics with insufficient known variables raises ValueError."""
        with self.assertRaises(ValueError):
            self.solver.solve_kinematics(u=Decimal('0'), a=Decimal('9.81')) # Only 2 knowns

    def test_solve_kinematics_all_knowns_raises_error(self):
        """Test kinematics with all variables known raises ValueError."""
        with self.assertRaises(ValueError):
            self.solver.solve_kinematics(u=Decimal('0'), v=Decimal('10'), a=Decimal('2'), t=Decimal('5'), s=Decimal('25'))

    def test_solve_kinematics_zero_time_for_accel(self):
        """Test kinematics solving for 'a' with zero time."""
        with self.assertRaises(ValueError) as cm:
            self.solver.solve_kinematics(u=Decimal('0'), v=Decimal('10'), t=Decimal('0'))
        self.assertIn("Time cannot be zero for acceleration calculation.", str(cm.exception))

    # --- Tests for solve_dynamics ---
    def test_solve_dynamics_solve_force(self):
        """Test solving for force (F = ma)."""
        # m=10, a=5 => F = 10*5 = 50
        result, _ = self.solver.solve_dynamics(mass=Decimal('10'), acceleration=Decimal('5'))
        self.assertEqual(result, "The unknown force is 50.00")

    def test_solve_dynamics_solve_mass(self):
        """Test solving for mass (m = F/a)."""
        # F=100, a=10 => m = 100/10 = 10
        result, _ = self.solver.solve_dynamics(force=Decimal('100'), acceleration=Decimal('10'))
        self.assertEqual(result, "The unknown mass is 10.00")

    def test_solve_dynamics_solve_acceleration(self):
        """Test solving for acceleration (a = F/m)."""
        # F=50, m=5 => a = 50/5 = 10
        result, _ = self.solver.solve_dynamics(force=Decimal('50'), mass=Decimal('5'))
        self.assertEqual(result, "The unknown acceleration is 10.00")

    def test_solve_dynamics_insufficient_knowns_raises_error(self):
        """Test dynamics with insufficient known variables raises ValueError."""
        with self.assertRaises(ValueError):
            self.solver.solve_dynamics(mass=Decimal('10')) # Only 1 known

    def test_solve_dynamics_all_knowns_raises_error(self):
        """Test dynamics with all variables known raises ValueError."""
        with self.assertRaises(ValueError):
            self.solver.solve_dynamics(mass=Decimal('10'), acceleration=Decimal('5'), force=Decimal('50'))

    def test_solve_dynamics_zero_accel_for_mass(self):
        """Test dynamics solving for mass with zero acceleration."""
        with self.assertRaises(ValueError) as cm:
            self.solver.solve_dynamics(force=Decimal('100'), acceleration=Decimal('0'))
        self.assertIn("Acceleration cannot be zero when solving for mass.", str(cm.exception))

    def test_solve_dynamics_zero_mass_for_accel(self):
        """Test dynamics solving for acceleration with zero mass."""
        with self.assertRaises(ValueError) as cm:
            self.solver.solve_dynamics(force=Decimal('50'), mass=Decimal('0'))
        self.assertIn("Mass cannot be zero when solving for acceleration.", str(cm.exception))

    # --- Tests for calculate_kinetic_energy ---
    def test_calculate_kinetic_energy_basic(self):
        """Test basic kinetic energy calculation."""
        # KE = 0.5 * 2kg * (10m/s)^2 = 0.5 * 2 * 100 = 100 J
        result, _ = self.solver.calculate_kinetic_energy(mass=Decimal('2'), velocity=Decimal('10'))
        self.assertEqual(result, "Kinetic Energy: 100.00 J")

    def test_calculate_kinetic_energy_zero_velocity(self):
        """Test kinetic energy with zero velocity."""
        result, _ = self.solver.calculate_kinetic_energy(mass=Decimal('5'), velocity=Decimal('0'))
        self.assertEqual(result, "Kinetic Energy: 0.00 J")

    def test_calculate_kinetic_energy_negative_mass_raises_error(self):
        """Test KE with negative mass raises ValueError."""
        with self.assertRaises(ValueError):
            self.solver.calculate_kinetic_energy(mass=Decimal('-1'), velocity=Decimal('10'))

    # --- Tests for calculate_potential_energy ---
    def test_calculate_potential_energy_basic(self):
        """Test basic potential energy calculation."""
        # PE = 10kg * 9.81m/s^2 * 5m = 490.5 J
        result, _ = self.solver.calculate_potential_energy(mass=Decimal('10'), height=Decimal('5'))
        self.assertEqual(result, "Gravitational Potential Energy: 490.50 J")

    def test_calculate_potential_energy_zero_height(self):
        """Test potential energy at zero height."""
        result, _ = self.solver.calculate_potential_energy(mass=Decimal('10'), height=Decimal('0'))
        self.assertEqual(result, "Gravitational Potential Energy: 0.00 J")

    def test_calculate_potential_energy_negative_mass_raises_error(self):
        """Test PE with negative mass raises ValueError."""
        with self.assertRaises(ValueError):
            self.solver.calculate_potential_energy(mass=Decimal('-1'), height=Decimal('5'))

    # --- Tests for calculate_work_done ---
    def test_calculate_work_done_parallel(self):
        """Test work done when force and displacement are parallel (angle = 0)."""
        # W = 10N * 5m * cos(0) = 50 J
        result, _ = self.solver.calculate_work_done(force=Decimal('10'), distance=Decimal('5'), angle_deg=Decimal('0'))
        self.assertEqual(result, "Work Done: 50.00 J")

    def test_calculate_work_done_perpendicular(self):
        """Test work done when force and displacement are perpendicular (angle = 90)."""
        # W = 10N * 5m * cos(90) = 0 J
        result, _ = self.solver.calculate_work_done(force=Decimal('10'), distance=Decimal('5'), angle_deg=Decimal('90'))
        self.assertEqual(result, "Work Done: 0.00 J")

    def test_calculate_work_done_opposite(self):
        """Test work done when force and displacement are opposite (angle = 180)."""
        # W = 10N * 5m * cos(180) = -50 J
        result, _ = self.solver.calculate_work_done(force=Decimal('10'), distance=Decimal('5'), angle_deg=Decimal('180'))
        self.assertEqual(result, "Work Done: -50.00 J")

    def test_calculate_work_done_non_zero_angle(self):
        """Test work done with a non-zero, non-90 angle."""
        # W = 10N * 5m * cos(60) = 50 * 0.5 = 25 J
        result, _ = self.solver.calculate_work_done(force=Decimal('10'), distance=Decimal('5'), angle_deg=Decimal('60'))
        self.assertEqual(result, "Work Done: 25.00 J")

    def test_calculate_work_done_invalid_angle_type_raises_error(self):
        """Test work done with invalid angle type."""
        with self.assertRaises(ValueError):
            self.solver.calculate_work_done(force=Decimal('10'), distance=Decimal('5'), angle_deg="abc") # type: ignore


if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)

