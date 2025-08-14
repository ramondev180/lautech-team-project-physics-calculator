# reporting/solution_reporter.py
"""
Module for generating detailed physics solution reports.

This module defines the SolutionReporter class, which compiles a problem's
details, derivation, and solution into a structured and readable report format.
"""

class SolutionReporter:
    """
    Generates comprehensive solution reports for physics problems.
    """

    def generate_report(self, title: str, problem_statement: str, given_data: str,
                        equation_used: str, step_by_step_derivation: str,
                        final_result: str, notes: str = "") -> str:
        """
        Generates a detailed solution report for a physics problem.

        Args:
            title (str): The title of the report (e.g., "Kinematics Problem 1").
            problem_statement (str): The full statement of the problem.
            given_data (str): A string listing the given variables and their values.
            equation_used (str): The primary equation used to solve the problem.
            step_by_step_derivation (str): A detailed, multi-line derivation of the solution.
            final_result (str): The final calculated result.
            notes (str, optional): Any additional notes or comments. Defaults to "".

        Returns:
            str: A formatted string representing the complete solution report.

        Raises:
            ValueError: If critical inputs are empty.
        """
        if not title:
            raise ValueError("Report title cannot be empty.")
        if not problem_statement:
            raise ValueError("Problem statement cannot be empty.")
        if not given_data:
            raise ValueError("Given data cannot be empty.")
        if not equation_used:
            raise ValueError("Equation used cannot be empty.")
        if not step_by_step_derivation:
            raise ValueError("Step-by-step derivation cannot be empty.")
        if not final_result:
            raise ValueError("Final result cannot be empty.")

        report_lines = []

        # Report Header
        report_lines.append("=" * 80)
        report_lines.append(f"{'':<20} {title.upper():^40} {'':<20}")
        report_lines.append("=" * 80)
        report_lines.append("\n")

        # Problem Statement
        report_lines.append("--- PROBLEM STATEMENT ---")
        report_lines.append(problem_statement)
        report_lines.append("\n")

        # Given Data
        report_lines.append("--- GIVEN DATA ---")
        report_lines.append(given_data)
        report_lines.append("\n")

        # Equation Used
        report_lines.append("--- EQUATION USED ---")
        report_lines.append(equation_used)
        report_lines.append("\n")

        # Step-by-Step Derivation
        report_lines.append("--- STEP-BY-STEP DERIVATION ---")
        report_lines.append(step_by_step_derivation)
        report_lines.append("\n")

        # Final Result
        report_lines.append("--- FINAL RESULT ---")
        report_lines.append(final_result)
        report_lines.append("\n")

        # Notes (Optional)
        if notes:
            report_lines.append("--- NOTES ---")
            report_lines.append(notes)
            report_lines.append("\n")

        # Report Footer
        report_lines.append("=" * 80)
        report_lines.append(f"{'':<25} END OF SOLUTION REPORT {'':<25}")
        report_lines.append("=" * 80)

        return "\n".join(report_lines)

