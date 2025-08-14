# # main.py
# """
# Quantum Solver: Physics Calculation Tool

# This is the main entry point for the Quantum Solver CLI application.
# It provides a menu-driven interface for users to access various physics calculation tools,
# including mechanics, electromagnetism, thermodynamics, unit conversion,
# dimensional consistency validation, and detailed solution report generation.

# Author: Alex Doe
# Version: 1.0
# Date: July 26, 2025
# """

import sys
import os
from decimal import Decimal, getcontext

# Set precision for Decimal calculations to avoid floating-point issues

# Import modules from subdirectories
try:
    from physics_calculators.mechanics import MechanicsSolver
    from physics_calculators.thermodynamics import ThermodynamicsSolver
    from utils.unit_converter import UnitConverter
    from utils.dimensional_validator import DimensionalValidator
    from physics_calculators.electromagnetism import ElectromagnetismSolver
    from reporting.solution_reporter import SolutionReporter
    from utils.input_validator import get_numeric_input, get_string_input, get_yes_no_input
    from utils.file_handler import save_report_to_file
except ImportError as e:
    print(f"Error importing modules: {e}")
    print("Please ensure all Python files are in their correct directories.")
    sys.exit(1)

def display_main_menu():
    """Displays the main menu options to the user with a descriptive introduction."""
    print("\n" + "="*50)
    print("        Quantum Solver: Physics Tool")
    print("="*50)
    print("\nWelcome to Quantum Solver, your comprehensive command-line physics calculation tool!")
    print("This application helps you solve problems across various domains of physics,")
    print("perform unit conversions, and generate detailed solution reports.")
    print("\nSelect a physics domain or utility below to get started:")
    print("\n1. Mechanics Problems (Kinematics, Dynamics, Energy)")
    print("2. Electromagnetism Calculations (Coulomb's Law, Magnetic Fields)")
    print("3. Thermodynamics Problems (Heat Transfer, Gas Laws)")
    print("4. Unit Converter")
    print("5. Dimensional Consistency Validator")
    print("6. Generate Solution Report")
    print("7. Exit")
    print("="*50)

def run_mechanics_tool():
    """Handles the interaction for Mechanics problems."""
    print("\n--- Mechanics Problems ---")
    solver = MechanicsSolver()

    while True:
        print("\nSelect a Mechanics Topic:")
        print("1. Kinematics (Constant Acceleration)")
        print("2. Dynamics (Newton's Second Law)")
        print("3. Energy (Kinetic, Potential, Work)")
        print("4. Back to Main Menu")

        choice = get_numeric_input("Enter your choice: ", int, min_val=1, max_val=4)

        if choice == 1:
            print("\n--- Kinematics Solver ---")
            print("Calculate one unknown from initial velocity, final velocity, acceleration, time, or displacement.")
            initial_v = get_numeric_input("Enter Initial Velocity (m/s, leave blank if unknown): ", Decimal, allow_empty=True)
            final_v = get_numeric_input("Enter Final Velocity (m/s, leave blank if unknown): ", Decimal, allow_empty=True)
            acceleration = get_numeric_input("Enter Acceleration (m/s^2, leave blank if unknown): ", Decimal, allow_empty=True)
            time = get_numeric_input("Enter Time (s, leave blank if unknown): ", Decimal, allow_empty=True)
            displacement = get_numeric_input("Enter Displacement (m, leave blank if unknown): ", Decimal, allow_empty=True)

            try:
                result, derivation = solver.solve_kinematics(initial_v, final_v, acceleration, time, displacement)
                print(f"\nResult: {result}")
                if get_yes_no_input("Do you want to see the step-by-step derivation? (yes/no): "):
                    print("\n--- Derivation ---")
                    print(derivation)
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

        elif choice == 2:
            print("\n--- Dynamics Solver (F=ma) ---")
            mass = get_numeric_input("Enter Mass (kg, leave blank if unknown): ", Decimal, allow_empty=True)
            acceleration = get_numeric_input("Enter Acceleration (m/s^2, leave blank if unknown): ", Decimal, allow_empty=True)
            force = get_numeric_input("Enter Force (N, leave blank if unknown): ", Decimal, allow_empty=True)

            try:
                result, derivation = solver.solve_dynamics(mass, acceleration, force)
                print(f"\nResult: {result}")
                if get_yes_no_input("Do you want to see the step-by-step derivation? (yes/no): "):
                    print("\n--- Derivation ---")
                    print(derivation)
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

        elif choice == 3:
            print("\n--- Energy Calculator ---")
            print("Select an energy calculation:")
            print("1. Kinetic Energy (KE = 0.5 * m * v^2)")
            print("2. Gravitational Potential Energy (PE = m * g * h)")
            print("3. Work Done (W = F * d * cos(theta))")
            energy_choice = get_numeric_input("Enter your choice: ", int, min_val=1, max_val=3)

            try:
                result, derivation = "", ""
                if energy_choice == 1:
                    mass = get_numeric_input("Enter Mass (kg): ", Decimal, min_val=Decimal('0'))
                    velocity = get_numeric_input("Enter Velocity (m/s): ", Decimal)
                    result, derivation = solver.calculate_kinetic_energy(mass, velocity)
                elif energy_choice == 2:
                    mass = get_numeric_input("Enter Mass (kg): ", Decimal, min_val=Decimal('0'))
                    height = get_numeric_input("Enter Height (m): ", Decimal)
                    result, derivation = solver.calculate_potential_energy(mass, height)
                elif energy_choice == 3:
                    force = get_numeric_input("Enter Force (N): ", Decimal)
                    distance = get_numeric_input("Enter Distance (m): ", Decimal)
                    angle_deg = get_numeric_input("Enter Angle between Force and Displacement (degrees, 0 for parallel): ", Decimal)
                    result, derivation = solver.calculate_work_done(force, distance, angle_deg)
                
                print(f"\nResult: {result}")
                if get_yes_no_input("Do you want to see the step-by-step derivation? (yes/no): "):
                    print("\n--- Derivation ---")
                    print(derivation)
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

        elif choice == 4:
            break

def run_electromagnetism_tool():
    """Handles the interaction for Electromagnetism problems."""
    print("\n--- Electromagnetism Calculations ---")
    solver = ElectromagnetismSolver()

    while True:
        print("\nSelect an Electromagnetism Topic:")
        print("1. Coulomb's Law (Force between two point charges)")
        print("2. Electric Field (due to a point charge)")
        print("3. Magnetic Field (due to a long straight wire)")
        print("4. Back to Main Menu")

        choice = get_numeric_input("Enter your choice: ", int, min_val=1, max_val=4)

        if choice == 1:
            print("\n--- Coulomb's Law ---")
            q1 = get_numeric_input("Enter Charge 1 (Coulombs, C): ", Decimal)
            q2 = get_numeric_input("Enter Charge 2 (Coulombs, C): ", Decimal)
            r = get_numeric_input("Enter Distance between charges (meters, m): ", Decimal, min_val=Decimal('0'))
            
            try:
                result, derivation = solver.coulombs_law(q1, q2, r)
                print(f"\nResult: {result}")
                if get_yes_no_input("Do you want to see the step-by-step derivation? (yes/no): "):
                    print("\n--- Derivation ---")
                    print(derivation)
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

        elif choice == 2:
            print("\n--- Electric Field ---")
            q = get_numeric_input("Enter Point Charge (Coulombs, C): ", Decimal)
            r = get_numeric_input("Enter Distance from charge (meters, m): ", Decimal, min_val=Decimal('0'))
            
            try:
                result, derivation = solver.electric_field_point_charge(q, r)
                print(f"\nResult: {result}")
                if get_yes_no_input("Do you want to see the step-by-step derivation? (yes/no): "):
                    print("\n--- Derivation ---")
                    print(derivation)
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

        elif choice == 3:
            print("\n--- Magnetic Field (Long Straight Wire) ---")
            current = get_numeric_input("Enter Current (Amperes, A): ", Decimal)
            distance = get_numeric_input("Enter Perpendicular Distance from wire (meters, m): ", Decimal, min_val=Decimal('0'))
            
            try:
                result, derivation = solver.magnetic_field_long_wire(current, distance)
                print(f"\nResult: {result}")
                if get_yes_no_input("Do you want to see the step-by-step derivation? (yes/no): "):
                    print("\n--- Derivation ---")
                    print(derivation)
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

        elif choice == 4:
            break

def run_thermodynamics_tool():
    """Handles the interaction for Thermodynamics problems."""
    print("\n--- Thermodynamics Problems ---")
    solver = ThermodynamicsSolver()

    while True:
        print("\nSelect a Thermodynamics Topic:")
        print("1. Heat Transfer (Q = mcΔT or Q = mL)")
        print("2. Gas Laws (Boyle's, Charles', Gay-Lussac's, Ideal Gas Law)")
        print("3. Back to Main Menu")

        choice = get_numeric_input("Enter your choice: ", int, min_val=1, max_val=3)

        if choice == 1:
            print("\n--- Heat Transfer ---")
            print("Select calculation type:")
            print("1. Heat transfer with temperature change (Q = mcΔT)")
            print("2. Heat transfer with phase change (Q = mL)")
            heat_choice = get_numeric_input("Enter your choice: ", int, min_val=1, max_val=2)

            try:
                result, derivation = "", ""
                if heat_choice == 1:
                    mass = get_numeric_input("Enter Mass (kg): ", Decimal, min_val=Decimal('0'))
                    specific_heat = get_numeric_input("Enter Specific Heat Capacity (J/kg°C): ", Decimal, min_val=Decimal('0'))
                    delta_t = get_numeric_input("Enter Change in Temperature (°C): ", Decimal)
                    result, derivation = solver.heat_transfer_temp_change(mass, specific_heat, delta_t)
                elif heat_choice == 2:
                    mass = get_numeric_input("Enter Mass (kg): ", Decimal, min_val=Decimal('0'))
                    latent_heat = get_numeric_input("Enter Latent Heat (J/kg): ", Decimal, min_val=Decimal('0'))
                    result, derivation = solver.heat_transfer_phase_change(mass, latent_heat)
                
                print(f"\nResult: {result}")
                if get_yes_no_input("Do you want to see the step-by-step derivation? (yes/no): "):
                    print("\n--- Derivation ---")
                    print(derivation)
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

        elif choice == 2:
            print("\n--- Gas Laws ---")
            print("Select a Gas Law:")
            print("1. Ideal Gas Law (PV = nRT)")
            print("2. Boyle's Law (P1V1 = P2V2)")
            print("3. Charles's Law (V1/T1 = V2/T2)")
            print("4. Gay-Lussac's Law (P1/T1 = P2/T2)")
            gas_choice = get_numeric_input("Enter your choice: ", int, min_val=1, max_val=4)

            try:
                result, derivation = "", ""
                if gas_choice == 1:
                    pressure = get_numeric_input("Enter Pressure (Pa, leave blank if unknown): ", Decimal, allow_empty=True)
                    volume = get_numeric_input("Enter Volume (m^3, leave blank if unknown): ", Decimal, allow_empty=True)
                    moles = get_numeric_input("Enter Moles (mol, leave blank if unknown): ", Decimal, allow_empty=True)
                    temperature = get_numeric_input("Enter Temperature (K, leave blank if unknown): ", Decimal, allow_empty=True)
                    result, derivation = solver.ideal_gas_law(pressure, volume, moles, temperature)
                elif gas_choice == 2:
                    p1 = get_numeric_input("Enter Initial Pressure (Pa): ", Decimal)
                    v1 = get_numeric_input("Enter Initial Volume (m^3): ", Decimal)
                    p2 = get_numeric_input("Enter Final Pressure (Pa, leave blank if unknown): ", Decimal, allow_empty=True)
                    v2 = get_numeric_input("Enter Final Volume (m^3, leave blank if unknown): ", Decimal, allow_empty=True)
                    result, derivation = solver.boyles_law(p1, v1, p2, v2)
                elif gas_choice == 3:
                    v1 = get_numeric_input("Enter Initial Volume (m^3): ", Decimal)
                    t1 = get_numeric_input("Enter Initial Temperature (K): ", Decimal, min_val=Decimal('0'))
                    v2 = get_numeric_input("Enter Final Volume (m^3, leave blank if unknown): ", Decimal, allow_empty=True)
                    t2 = get_numeric_input("Enter Final Temperature (K, leave blank if unknown): ", Decimal, allow_empty=True)
                    result, derivation = solver.charles_law(v1, t1, v2, t2)
                elif gas_choice == 4:
                    p1 = get_numeric_input("Enter Initial Pressure (Pa): ", Decimal)
                    t1 = get_numeric_input("Enter Initial Temperature (K): ", Decimal, min_val=Decimal('0'))
                    p2 = get_numeric_input("Enter Final Pressure (Pa, leave blank if unknown): ", Decimal, allow_empty=True)
                    t2 = get_numeric_input("Enter Final Temperature (K, leave blank if unknown): ", Decimal, allow_empty=True)
                    result, derivation = solver.gay_lussacs_law(p1, t1, p2, t2)
                
                print(f"\nResult: {result}")
                if get_yes_no_input("Do you want to see the step-by-step derivation? (yes/no): "):
                    print("\n--- Derivation ---")
                    print(derivation)
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

        elif choice == 3:
            break

def run_unit_converter_tool():
    """Handles the interaction for the Unit Converter."""
    print("\n--- Unit Converter ---")
    converter = UnitConverter()

    print("\nSupported Categories: Length, Mass, Time, Temperature, Force, Energy, Pressure, Volume, Current, Charge, MagneticField")
    category = get_string_input("Enter the unit category (e.g., Length): ").strip().capitalize()
    from_unit = get_string_input("Enter the unit to convert FROM (e.g., meter, foot): ").strip().lower()
    to_unit = get_string_input("Enter the unit to convert TO (e.g., kilometer, mile): ").strip().lower()
    amount = get_numeric_input(f"Enter the amount in {from_unit}: ", Decimal)

    try:
        converted_amount = converter.convert(amount, from_unit, to_unit, category)
        print(f"\n{amount} {from_unit} is equal to {converted_amount} {to_unit}")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred during conversion: {e}")

def run_dimensional_validator_tool():
    """Handles the interaction for the Dimensional Consistency Validator."""
    print("\n--- Dimensional Consistency Validator ---")
    validator = DimensionalValidator()

    print("\nThis tool checks dimensional consistency for common physics equations.")
    print("Select an equation to validate:")
    print("1. Force (F = ma)")
    print("2. Kinetic Energy (KE = 0.5 * m * v^2)")
    print("3. Work Done (W = F * d)")
    print("4. Coulomb's Law (F = k * q1 * q2 / r^2)")
    print("5. Ideal Gas Law (PV = nRT)")
    print("6. Back to Main Menu")

    choice = get_numeric_input("Enter your choice: ", int, min_val=1, max_val=6)

    try:
        if choice == 1:
            print("\n--- Validating F = ma ---")
            mass_unit = get_string_input("Enter unit for mass (e.g., kg): ").strip().lower()
            accel_unit = get_string_input("Enter unit for acceleration (e.g., m/s^2): ").strip().lower()
            force_unit = get_string_input("Enter unit for force (e.g., N): ").strip().lower()
            is_consistent, explanation = validator.validate_force_equation(mass_unit, accel_unit, force_unit)
        elif choice == 2:
            print("\n--- Validating KE = 0.5 * m * v^2 ---")
            mass_unit = get_string_input("Enter unit for mass (e.g., kg): ").strip().lower()
            velocity_unit = get_string_input("Enter unit for velocity (e.g., m/s): ").strip().lower()
            energy_unit = get_string_input("Enter unit for energy (e.g., J): ").strip().lower()
            is_consistent, explanation = validator.validate_kinetic_energy_equation(mass_unit, velocity_unit, energy_unit)
        elif choice == 3:
            print("\n--- Validating W = F * d ---")
            force_unit = get_string_input("Enter unit for force (e.g., N): ").strip().lower()
            distance_unit = get_string_input("Enter unit for distance (e.g., m): ").strip().lower()
            work_unit = get_string_input("Enter unit for work (e.g., J): ").strip().lower()
            is_consistent, explanation = validator.validate_work_equation(force_unit, distance_unit, work_unit)
        elif choice == 4:
            print("\n--- Validating F = k * q1 * q2 / r^2 ---")
            q_unit = get_string_input("Enter unit for charge (e.g., C): ").strip().lower()
            r_unit = get_string_input("Enter unit for distance (e.g., m): ").strip().lower()
            force_unit = get_string_input("Enter unit for force (e.g., N): ").strip().lower()
            is_consistent, explanation = validator.validate_coulombs_law_equation(q_unit, r_unit, force_unit)
        elif choice == 5:
            print("\n--- Validating PV = nRT ---")
            p_unit = get_string_input("Enter unit for pressure (e.g., Pa): ").strip().lower()
            v_unit = get_string_input("Enter unit for volume (e.g., m^3): ").strip().lower()
            n_unit = get_string_input("Enter unit for moles (e.g., mol): ").strip().lower()
            t_unit = get_string_input("Enter unit for temperature (e.g., K): ").strip().lower()
            is_consistent, explanation = validator.validate_ideal_gas_law_equation(p_unit, v_unit, n_unit, t_unit)
        elif choice == 6:
            return # Back to main menu
        else:
            print("Invalid choice.")
            return

        if is_consistent:
            print("\nDimensional Consistency: ✅ Consistent")
        else:
            print("\nDimensional Consistency: ❌ Inconsistent")
        print(explanation)

    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def run_solution_report_generator_tool():
    """Handles the interaction for the Solution Report Generator."""
    print("\n--- Solution Report Generator ---")
    reporter = SolutionReporter()

    report_title = get_string_input("Enter a title for your solution report: ")
    problem_statement = get_string_input("Enter the problem statement: ")
    given_data = get_string_input("Enter given data (e.g., 'm = 5 kg, v = 10 m/s'): ")
    equation_used = get_string_input("Enter the equation used (e.g., F = ma): ")
    step_by_step_derivation = get_string_input("Enter step-by-step derivation (multi-line, press Enter twice to finish): ")
    final_result = get_string_input("Enter the final result: ")
    notes = get_string_input("Enter any additional notes: ", allow_empty=True)

    try:
        full_report_content = reporter.generate_report(
            title=report_title,
            problem_statement=problem_statement,
            given_data=given_data,
            equation_used=equation_used,
            step_by_step_derivation=step_by_step_derivation,
            final_result=final_result,
            notes=notes
        )
        print("\n" + "="*70)
        print("               Generated Solution Report")
        print("="*70)
        print(full_report_content)
        print("="*70)

        save_option = get_yes_no_input("Do you want to save this report to a file? (yes/no): ")
        if save_option:
            file_name = get_string_input("Enter filename (e.g., physics_solution.txt): ")
            save_report_to_file(full_report_content, file_name, directory="solutions")
            print(f"Report saved to solutions/{file_name}")

    except Exception as e:
        print(f"Error generating report: {e}")


def main():
    """Main function to run the Quantum Solver application."""
    while True:
        display_main_menu()
        choice = get_numeric_input("Enter your choice: ", int, min_val=1, max_val=7)

        if choice == 1:
            run_mechanics_tool()
        elif choice == 2:
            run_electromagnetism_tool()
        elif choice == 3:
            run_thermodynamics_tool()
        elif choice == 4:
            run_unit_converter_tool()
        elif choice == 5:
            run_dimensional_validator_tool()
        elif choice == 6:
            run_solution_report_generator_tool()
        elif choice == 7:
            print("\nThank you for using Quantum Solver. Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")

if __name__ == "__main__":
    main()

