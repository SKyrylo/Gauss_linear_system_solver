import numpy as np
from typing import Union, Tuple


def out_matrix(matrix: np.ndarray):
    for row in matrix:
        print(" ".join([f"{val:>8.3f}" for val in row]))


def out_config(config):
    print(f"~ Coefficient matrix:")
    out_matrix(np.array(config.coefficient_matrix))

    print(f"~ Constant vector:")
    out_matrix(np.array(config.constant_vector).reshape(-1, 1))


def check_convert_ndarray(array: list, type: str) -> Tuple[str, np.ndarray]:
    try:
        return f"All checks passed for {type}!", np.array(array)
    except ValueError:
        raise ValueError(f"Array elements must have equal shapes! Change in config file.")


def solve_linear_system_Gauss(coefs, consts) -> Union[np.ndarray, str]:
    try:
        rank_coefs = np.linalg.matrix_rank(coefs)
        system = np.hstack((coefs, consts.reshape(-1, 1)))
        rank_system = np.linalg.matrix_rank(system)
        n = coefs.shape[0]

        if rank_coefs < rank_system:
            return "System is incompatible -> no solutions."
        elif rank_coefs < n:
            return "System has infinite solutions."
        else:
            x = np.linalg.solve(coefs, consts)
            if np.any(np.abs(x) > np.finfo(np.float64).max):
                return "Overflow while computing."
            return np.array([repr(val) for val in x])
    except np.linalg.LinAlgError:
        return "Singular matrix -> no single solution for system."
