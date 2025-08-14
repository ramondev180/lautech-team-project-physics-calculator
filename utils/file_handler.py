"""
Module for file handling operations, specifically for saving reports.

This module provides utility functions to save generated reports
to text files, ensuring proper directory creation and error handling.
"""

import os

def save_report_to_file(content: str, filename: str, directory: str = "reports"):
    """
    Saves the given content to a file within a specified directory.

    Args:
        content (str): The string content to be written to the file.
        filename (str): The name of the file (e.g., "my_report.txt").
        directory (str, optional): The subdirectory to save the file in.
                                   Defaults to "reports".

    Raises:
        IOError: If there's an issue creating the directory or writing the file.
    """
    # Create the directory if it doesn't exist
    if not os.path.exists(directory):
        try:
            os.makedirs(directory)
            print(f"Created directory: {directory}")
        except OSError as e:
            raise IOError(f"Error creating directory '{directory}': {e}")

    file_path = os.path.join(directory, filename)

    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Report successfully saved to: {file_path}")
    except IOError as e:
        raise IOError(f"Error writing report to file '{file_path}': {e}")
    except Exception as e:
        raise Exception(f"An unexpected error occurred while saving file: {e}")

