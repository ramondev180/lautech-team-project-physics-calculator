# physics_calculators/mechanics.py
"""
Module for solving mechanics problems including kinematics, dynamics, and energy.

This module defines the MechanicsSolver class, which provides methods to
calculate various quantities in mechanics, along with step-by-step derivations.
"""

from decimal import Decimal, InvalidOperation, getcontext
import math

# Set precision for Decimal calculations
getcontext().prec = 10

class MechanicsSolver:
    """
    Solves problems related to kinematics, dynamics, and energy.
    """

    def solve_kinematics(self, u: Decimal = None, v: Decimal = None, a: Decimal = None,
                         t: Decimal = None, s: Decimal = None) -> tuple[str, str]:
        """
        Solves for an unknown in kinematics equations (constant acceleration).
        Requires exactly 3 known variables out of u, v, a, t, s.

        Equations:
        1. v = u + at
        2. s = ut + 0.5at^2
        3. v^2 = u^2 + 2as
        4. s = 0.5(u + v)t

        Args:
            u (Decimal): Initial velocity (m/s).
            v (Decimal): Final velocity (m/s).
            a (Decimal): Acceleration (m/s^2).
            t (Decimal): Time (s).
            s (Decimal): Displacement (m).

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If an invalid number of known variables is provided, or if a solution is impossible.
        """
        known_vars = {
            'u': u, 'v': v, 'a': a, 't': t, 's': s
        }
        known_count = sum(1 for val in known_vars.values() if val is not None)
        unknown_var = next((key for key, val in known_vars.items() if val is None), None)

        if known_count != 4: # Changed from 3 to 4 as we want to solve for 1 unknown given 4 knowns
            raise ValueError("Please provide exactly 4 known variables to solve for one unknown.")
        if unknown_var is None:
            raise ValueError("All variables are known. There is no unknown to solve for.")

        u_val, v_val, a_val, t_val, s_val = u, v, a, t, s
        result = Decimal('0')
        derivation = ""

        try:
            if unknown_var == 'v':
                # Use v = u + at
                if u_val is not None and a_val is not None and t_val is not None:
                    result = u_val + a_val * t_val
                    derivation = f"Using equation: v = u + at\nv = {u_val} + ({a_val} * {t_val})\nv = {u_val} + {a_val * t_val}\nv = {result} m/s"
                # Use v^2 = u^2 + 2as
                elif u_val is not None and a_val is not None and s_val is not None:
                    if (u_val**2 + Decimal(2)*a_val*s_val) < 0:
                        raise ValueError("Cannot calculate real final velocity: argument to square root is negative.")
                    result = (u_val**2 + Decimal(2)*a_val*s_val).sqrt()
                    derivation = f"Using equation: v^2 = u^2 + 2as\nv^2 = ({u_val})^2 + 2 * {a_val} * {s_val}\nv^2 = {u_val**2} + {Decimal(2)*a_val*s_val}\nv = sqrt({u_val**2 + Decimal(2)*a_val*s_val})\nv = {result} m/s"
                # Use s = 0.5(u + v)t => v = (2s/t) - u
                elif u_val is not None and s_val is not None and t_val is not None:
                    if t_val == 0: raise ValueError("Time cannot be zero for this calculation.")
                    result = (Decimal(2)*s_val/t_val) - u_val
                    derivation = f"Using equation: s = 0.5(u + v)t => v = (2s/t) - u\nv = (2 * {s_val} / {t_val}) - {u_val}\nv = {Decimal(2)*s_val/t_val} - {u_val}\nv = {result} m/s"
                else:
                    raise ValueError("Insufficient known variables to solve for final velocity (v).")

            elif unknown_var == 'u':
                # Use v = u + at => u = v - at
                if v_val is not None and a_val is not None and t_val is not None:
                    result = v_val - a_val * t_val
                    derivation = f"Using equation: v = u + at => u = v - at\nu = {v_val} - ({a_val} * {t_val})\nu = {v_val} - {a_val * t_val}\nu = {result} m/s"
                # Use s = ut + 0.5at^2 (quadratic formula for u) - complex for CLI, avoid if possible
                # Use v^2 = u^2 + 2as => u = sqrt(v^2 - 2as)
                elif v_val is not None and a_val is not None and s_val is not None:
                    if (v_val**2 - Decimal(2)*a_val*s_val) < 0:
                        raise ValueError("Cannot calculate real initial velocity: argument to square root is negative.")
                    result = (v_val**2 - Decimal(2)*a_val*s_val).sqrt()
                    derivation = f"Using equation: v^2 = u^2 + 2as => u^2 = v^2 - 2as => u = sqrt(v^2 - 2as)\nu = sqrt(({v_val})^2 - 2 * {a_val} * {s_val})\nu = sqrt({v_val**2} - {Decimal(2)*a_val*s_val})\nu = {result} m/s"
                # Use s = 0.5(u + v)t => u = (2s/t) - v
                elif v_val is not None and s_val is not None and t_val is not None:
                    if t_val == 0: raise ValueError("Time cannot be zero for this calculation.")
                    result = (Decimal(2)*s_val/t_val) - v_val
                    derivation = f"Using equation: s = 0.5(u + v)t => u = (2s/t) - v\nu = (2 * {s_val} / {t_val}) - {v_val}\nu = {Decimal(2)*s_val/t_val} - {v_val}\nu = {result} m/s"
                else:
                    raise ValueError("Insufficient known variables to solve for initial velocity (u).")

            elif unknown_var == 'a':
                # Use v = u + at => a = (v - u) / t
                if u_val is not None and v_val is not None and t_val is not None:
                    if t_val == 0: raise ValueError("Time cannot be zero for acceleration calculation.")
                    result = (v_val - u_val) / t_val
                    derivation = f"Using equation: v = u + at => a = (v - u) / t\na = ({v_val} - {u_val}) / {t_val}\na = {v_val - u_val} / {t_val}\na = {result} m/s^2"
                # Use s = ut + 0.5at^2 => a = 2(s - ut) / t^2
                elif u_val is not None and s_val is not None and t_val is not None:
                    if t_val == 0: raise ValueError("Time cannot be zero for acceleration calculation.")
                    result = Decimal(2) * (s_val - u_val * t_val) / (t_val**2)
                    derivation = f"Using equation: s = ut + 0.5at^2 => a = 2(s - ut) / t^2\na = 2 * ({s_val} - {u_val} * {t_val}) / ({t_val})^2\na = 2 * ({s_val} - {u_val * t_val}) / {t_val**2}\na = {result} m/s^2"
                # Use v^2 = u^2 + 2as => a = (v^2 - u^2) / 2s
                elif u_val is not None and v_val is not None and s_val is not None:
                    if s_val == 0: raise ValueError("Displacement cannot be zero for acceleration calculation (if v != u).")
                    result = (v_val**2 - u_val**2) / (Decimal(2) * s_val)
                    derivation = f"Using equation: v^2 = u^2 + 2as => a = (v^2 - u^2) / 2s\na = (({v_val})^2 - ({u_val})^2) / (2 * {s_val})\na = ({v_val**2} - {u_val**2}) / {Decimal(2) * s_val}\na = {result} m/s^2"
                else:
                    raise ValueError("Insufficient known variables to solve for acceleration (a).")

            elif unknown_var == 't':
                # Use v = u + at => t = (v - u) / a
                if u_val is not None and v_val is not None and a_val is not None:
                    if a_val == 0: raise ValueError("Acceleration cannot be zero for time calculation (if v != u).")
                    result = (v_val - u_val) / a_val
                    derivation = f"Using equation: v = u + at => t = (v - u) / a\nt = ({v_val} - {u_val}) / {a_val}\nt = {v_val - u_val} / {a_val}\nt = {result} s"
                # Use s = 0.5(u + v)t => t = 2s / (u + v)
                elif u_val is not None and v_val is not None and s_val is not None:
                    if (u_val + v_val) == 0: raise ValueError("Sum of initial and final velocities cannot be zero for time calculation.")
                    result = Decimal(2) * s_val / (u_val + v_val)
                    derivation = f"Using equation: s = 0.5(u + v)t => t = 2s / (u + v)\nt = 2 * {s_val} / ({u_val} + {v_val})\nt = {Decimal(2) * s_val} / {u_val + v_val}\nt = {result} s"
                # Use s = ut + 0.5at^2 (quadratic formula for t) - complex for CLI, avoid if possible
                else:
                    raise ValueError("Insufficient known variables to solve for time (t).")

            elif unknown_var == 's':
                # Use s = ut + 0.5at^2
                if u_val is not None and a_val is not None and t_val is not None:
                    result = u_val * t_val + Decimal(0.5) * a_val * (t_val**2)
                    derivation = f"Using equation: s = ut + 0.5at^2\ns = {u_val} * {t_val} + 0.5 * {a_val} * ({t_val})^2\ns = {u_val * t_val} + {Decimal(0.5) * a_val * (t_val**2)}\ns = {result} m"
                # Use v^2 = u^2 + 2as => s = (v^2 - u^2) / 2a
                elif u_val is not None and v_val is not None and a_val is not None:
                    if a_val == 0: raise ValueError("Acceleration cannot be zero for displacement calculation (if v != u).")
                    result = (v_val**2 - u_val**2) / (Decimal(2) * a_val)
                    derivation = f"Using equation: v^2 = u^2 + 2as => s = (v^2 - u^2) / 2a\ns = (({v_val})^2 - ({u_val})^2) / (2 * {a_val})\ns = ({v_val**2} - {u_val**2}) / {Decimal(2) * a_val}\ns = {result} m"
                # Use s = 0.5(u + v)t
                elif u_val is not None and v_val is not None and t_val is not None:
                    result = Decimal(0.5) * (u_val + v_val) * t_val
                    derivation = f"Using equation: s = 0.5(u + v)t\ns = 0.5 * ({u_val} + {v_val}) * {t_val}\ns = 0.5 * {u_val + v_val} * {t_val}\ns = {result} m"
                else:
                    raise ValueError("Insufficient known variables to solve for displacement (s).")
            else:
                raise ValueError("Could not determine unknown variable or suitable equation.")

            return f"The unknown {unknown_var} is {result.quantize(Decimal('0.00'))}", derivation

        except InvalidOperation:
            raise ValueError("Invalid numeric operation during kinematics calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def solve_dynamics(self, mass: Decimal = None, acceleration: Decimal = None, force: Decimal = None) -> tuple[str, str]:
        """
        Solves problems using Newton's Second Law (F = ma).
        Requires exactly 2 known variables out of mass, acceleration, force.

        Args:
            mass (Decimal): Mass (kg).
            acceleration (Decimal): Acceleration (m/s^2).
            force (Decimal): Force (N).

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If an invalid number of known variables is provided, or if division by zero occurs.
        """
        known_vars = {
            'mass': mass, 'acceleration': acceleration, 'force': force
        }
        known_count = sum(1 for val in known_vars.values() if val is not None)
        unknown_var = next((key for key, val in known_vars.items() if val is None), None)

        if known_count != 2:
            raise ValueError("Please provide exactly 2 known variables to solve for one unknown in F=ma.")
        if unknown_var is None:
            raise ValueError("All variables are known. There is no unknown to solve for.")

        m_val, a_val, f_val = mass, acceleration, force
        result = Decimal('0')
        derivation = ""

        try:
            if unknown_var == 'force':
                result = m_val * a_val
                derivation = f"Using equation: F = ma\nF = {m_val} kg * {a_val} m/s^2\nF = {result} N"
            elif unknown_var == 'mass':
                if a_val == 0: raise ValueError("Acceleration cannot be zero when solving for mass.")
                result = f_val / a_val
                derivation = f"Using equation: F = ma => m = F / a\nm = {f_val} N / {a_val} m/s^2\nm = {result} kg"
            elif unknown_var == 'acceleration':
                if m_val == 0: raise ValueError("Mass cannot be zero when solving for acceleration.")
                result = f_val / m_val
                derivation = f"Using equation: F = ma => a = F / m\na = {f_val} N / {m_val} kg\na = {result} m/s^2"
            else:
                raise ValueError("Could not determine unknown variable or suitable equation.")

            return f"The unknown {unknown_var} is {result.quantize(Decimal('0.00'))}", derivation

        except InvalidOperation:
            raise ValueError("Invalid numeric operation during dynamics calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def calculate_kinetic_energy(self, mass: Decimal, velocity: Decimal) -> tuple[str, str]:
        """
        Calculates kinetic energy (KE = 0.5 * m * v^2).

        Args:
            mass (Decimal): Mass (kg). Must be non-negative.
            velocity (Decimal): Velocity (m/s).

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If mass is negative.
        """
        if mass < 0:
            raise ValueError("Mass cannot be negative.")
        try:
            ke = Decimal(0.5) * mass * (velocity**2)
            derivation = f"Using equation: KE = 0.5 * m * v^2\nKE = 0.5 * {mass} kg * ({velocity} m/s)^2\nKE = 0.5 * {mass} * {velocity**2}\nKE = {ke.quantize(Decimal('0.00'))} J"
            return f"Kinetic Energy: {ke.quantize(Decimal('0.00'))} J", derivation
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during KE calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def calculate_potential_energy(self, mass: Decimal, height: Decimal, g: Decimal = Decimal('9.81')) -> tuple[str, str]:
        """
        Calculates gravitational potential energy (PE = m * g * h).

        Args:
            mass (Decimal): Mass (kg). Must be non-negative.
            height (Decimal): Height (m).
            g (Decimal, optional): Acceleration due to gravity (m/s^2). Defaults to 9.81.

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If mass or g is negative.
        """
        if mass < 0:
            raise ValueError("Mass cannot be negative.")
        if g < 0:
            raise ValueError("Acceleration due to gravity (g) cannot be negative.")
        try:
            pe = mass * g * height
            derivation = f"Using equation: PE = mgh\nPE = {mass} kg * {g} m/s^2 * {height} m\nPE = {pe.quantize(Decimal('0.00'))} J"
            return f"Gravitational Potential Energy: {pe.quantize(Decimal('0.00'))} J", derivation
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during PE calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def calculate_work_done(self, force: Decimal, distance: Decimal, angle_deg: Decimal) -> tuple[str, str]:
        """
        Calculates work done (W = F * d * cos(theta)).

        Args:
            force (Decimal): Force (N).
            distance (Decimal): Distance (m).
            angle_deg (Decimal): Angle between force and displacement in degrees.

        Returns:
            tuple[str, str]: A tuple containing the result string and the derivation string.

        Raises:
            ValueError: If inputs lead to invalid operations.
        """
        try:
            angle_rad = Decimal(math.radians(float(angle_deg)))
            # Ensure cosine is calculated on a float, then convert back to Decimal
            cos_theta = Decimal(math.cos(float(angle_rad)))
            work = force * distance * cos_theta
            
            derivation = f"Using equation: W = F * d * cos(theta)\nW = {force} N * {distance} m * cos({angle_deg}°)\nW = {force * distance} * {cos_theta.quantize(Decimal('0.0001'))}\nW = {work.quantize(Decimal('0.00'))} J"
            return f"Work Done: {work.quantize(Decimal('0.00'))} J", derivation
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during Work Done calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")
        except TypeError:
            raise ValueError("Angle input must be a number.")

