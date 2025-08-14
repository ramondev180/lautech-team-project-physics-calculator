# utils/input_validator.py
"""
Module for robust user input validation.

This module provides utility functions to safely get various types of input
from the user, including numeric, string, and yes/no choices, with built-in
validation and error handling.
"""

from decimal import Decimal, InvalidOperation

def get_numeric_input(prompt: str, data_type: type, min_val=None, max_val=None, allow_empty: bool = False):
    """
    Prompts the user for numeric input and validates it.

    Args:
        prompt (str): The message to display to the user.
        data_type (type): The desired data type (e.g., int, float, Decimal).
        min_val (numeric, optional): The minimum allowed value. Defaults to None.
        max_val (numeric, optional): The maximum allowed value. Defaults to None.
        allow_empty (bool, optional): If True, an empty string input will return None. Defaults to False.

    Returns:
        The validated numeric input in the specified data_type, or None if allow_empty is True and input is empty.

    Raises:
        EOFError: If the user sends an EOF signal (Ctrl+D).
    """
    while True:
        try:
            user_input = input(prompt).strip()

            if not user_input:
                if allow_empty:
                    return None
                else:
                    print("Input cannot be empty. Please try again.")
                    continue

            if data_type == Decimal:
                value = Decimal(user_input)
            elif data_type == int:
                value = int(user_input)
            elif data_type == float:
                value = float(user_input)
            else:
                raise TypeError(f"Unsupported data type for numeric input: {data_type}")

            if min_val is not None and value < min_val:
                print(f"Input must be greater than or equal to {min_val}. Please try again.")
                continue
            if max_val is not None and value > max_val:
                print(f"Input must be less than or equal to {max_val}. Please try again.")
                continue

            return value
        except ValueError:
            print(f"Invalid input. Please enter a valid {data_type.__name__} number.")
        except InvalidOperation:
            print("Invalid numeric format. Please enter a valid number.")
        except EOFError:
            print("\nEOF received. Exiting input.")
            raise # Re-raise EOFError to be handled by the main application loop if needed
        except Exception as e:
            print(f"An unexpected error occurred: {e}. Please try again.")

def get_string_input(prompt: str, allow_empty: bool = False) -> str:
    """
    Prompts the user for string input.

    Args:
        prompt (str): The message to display to the user.
        allow_empty (bool, optional): If True, an empty string is allowed. Defaults to False.

    Returns:
        str: The validated string input.

    Raises:
        EOFError: If the user sends an EOF signal (Ctrl+D).
    """
    while True:
        try:
            user_input = input(prompt).strip()
            if not user_input and not allow_empty:
                print("Input cannot be empty. Please try again.")
                continue
            return user_input
        except EOFError:
            print("\nEOF received. Exiting input.")
            raise
        except Exception as e:
            print(f"An unexpected error occurred: {e}. Please try again.")

def get_yes_no_input(prompt: str) -> bool:
    """
    Prompts the user for a yes/no answer and returns a boolean.

    Args:
        prompt (str): The message to display to the user.

    Returns:
        bool: True if 'yes' (or 'y'), False if 'no' (or 'n').

    Raises:
        EOFError: If the user sends an EOF signal (Ctrl+D).
    """
    while True:
        try:
            user_input = input(f"{prompt} (yes/no): ").strip().lower()
            if user_input in ['yes', 'y']:
                return True
            elif user_input in ['no', 'n']:
                return False
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")
        except EOFError:
            print("\nEOF received. Exiting input.")
            raise
        except Exception as e:
            print(f"An unexpected error occurred: {e}. Please try again.")

