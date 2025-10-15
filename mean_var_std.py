"""
Module to calculate mean, variance, standard deviation, max, min, and sum for a 3x3 matrix.
"""
from typing import Dict, List, Union

import numpy as np


Number = Union[int, float]


def calculate(values: List[Number]) -> Dict[str, List[Union[List[float], float]]]:
    """Compute summary statistics for a 3x3 matrix created from the input list."""

    # If a list containing less than 9 elements is passed into the function,
    # it should raise a ValueError exception with the message: "List must contain nine numbers."
    if len(values) < 9:
        raise ValueError("List must contain nine numbers.")

    # Convert the list into a 3 x 3 Numpy array
    matrix = np.array(values).reshape(3, 3)

    # The values in the returned dictionary should be lists and not Numpy arrays
    column_stats = {
        'mean': matrix.mean(axis=0).tolist(),
        'variance': matrix.var(axis=0).tolist(),
        'standard deviation': matrix.std(axis=0).tolist(),
        'max': matrix.max(axis=0).tolist(),
        'min': matrix.min(axis=0).tolist(),
        'sum': matrix.sum(axis=0).tolist(),
    }

    row_stats = {
        'mean': matrix.mean(axis=1).tolist(),
        'variance': matrix.var(axis=1).tolist(),
        'standard deviation': matrix.std(axis=1).tolist(),
        'max': matrix.max(axis=1).tolist(),
        'min': matrix.min(axis=1).tolist(),
        'sum': matrix.sum(axis=1).tolist(),
    }

    flattened_stats = {
        'mean': matrix.mean().item(),
        'variance': matrix.var().item(),
        'standard deviation': matrix.std().item(),
        'max': matrix.max().item(),
        'min': matrix.min().item(),
        'sum': matrix.sum().item(),
    }

    calculations: Dict[str, List[Union[List[float], float]]] = {
        key: [col_values, row_stats[key], flattened_stats[key]]
        for key, col_values in column_stats.items()
    }

    return calculations
