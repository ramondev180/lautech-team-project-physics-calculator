# utils/unit_converter.py
"""
Module for unit conversion between different measurement systems.

This module defines the UnitConverter class, which loads conversion factors
from a JSON file and provides a method to convert quantities between units
within specified categories.
"""

from decimal import Decimal, InvalidOperation, getcontext
import json
import os

# Set precision for Decimal calculations
getcontext().prec = 5

class UnitConverter:
    """
    Handles unit conversions based on loaded conversion factors.
    """
    def __init__(self):
        """
        Initializes the UnitConverter by loading conversion factors.
        """
        self.conversion_factors = self._load_conversion_factors()

    def _load_conversion_factors(self) -> dict:
        """
        Loads unit conversion factors from a JSON file.

        The JSON structure is expected to be:
        {
            "Category": {
                "base_unit": "meter",
                "conversions": {
                    "meter": 1.0,
                    "kilometer": 1000.0,
                    "centimeter": 0.01,
                    "foot": 0.3048,
                    "inch": 0.0254
                }
            },
            ...
        }

        Returns:
            dict: A dictionary of conversion factors.
        """
        current_dir = os.path.dirname(__file__)
        data_dir = os.path.join(current_dir, '..', 'data')
        conversion_factors_file = os.path.join(data_dir, 'unit_conversion_factors.json')

        try:
            with open(conversion_factors_file, 'r') as f:
                factors = json.load(f)
                # Convert all factor values to Decimal for precision
                for category, data in factors.items():
                    if 'conversions' in data:
                        for unit, factor in data['conversions'].items():
                            factors[category]['conversions'][unit] = Decimal(str(factor))
                return factors
        except FileNotFoundError:
            print(f"Warning: Unit conversion factors file not found at {conversion_factors_file}. Using empty factors.")
            return {}
        except json.JSONDecodeError:
            print(f"Warning: Error decoding JSON from {conversion_factors_file}. Using empty factors.")
            return {}
        except Exception as e:
            print(f"An unexpected error occurred loading conversion factors: {e}. Using empty factors.")
            return {}

    def convert(self, amount: Decimal, from_unit: str, to_unit: str, category: str) -> Decimal:
        """
        Converts an amount from one unit to another within a specified category.

        Args:
            amount (Decimal): The amount to convert.
            from_unit (str): The unit to convert from (e.g., 'meters').
            to_unit (str): The unit to convert to (e.g., 'feet').
            category (str): The category of units (e.g., 'Length').

        Returns:
            Decimal: The converted amount.

        Raises:
            ValueError: If category, units, or conversion factors are not found, or if amount is invalid.
        """
        if not self.conversion_factors:
            raise ValueError("Conversion factors not loaded. Cannot perform conversion.")
        if amount is None:
            raise ValueError("Amount to convert cannot be None.")

        category = category.capitalize()
        from_unit = from_unit.lower()
        to_unit = to_unit.lower()

        if category not in self.conversion_factors:
            raise ValueError(f"Category '{category}' not found in conversion factors.")

        category_data = self.conversion_factors[category]['conversions']
        base_unit = self.conversion_factors[category].get('base_unit', None)

        if from_unit not in category_data:
            raise ValueError(f"Unit '{from_unit}' not found in category '{category}'.")
        if to_unit not in category_data:
            raise ValueError(f"Unit '{to_unit}' not found in category '{category}'.")

        if from_unit == to_unit:
            return amount.quantize(Decimal('0.00')) # Return with 2 decimal places for consistency

        try:
            # Convert from_unit to base unit
            from_factor = category_data[from_unit]
            amount_in_base = amount * from_factor

            # Convert from base unit to to_unit
            to_factor = category_data[to_unit]
            if to_factor == 0:
                raise ValueError(f"Conversion factor for '{to_unit}' is zero, cannot convert.")
            
            converted_amount = amount_in_base / to_factor
            return converted_amount.quantize(Decimal('0.00'))
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during unit conversion. Check amount and factors.")
        except Exception as e:
            raise Exception(f"An unexpected error occurred during conversion: {e}")

