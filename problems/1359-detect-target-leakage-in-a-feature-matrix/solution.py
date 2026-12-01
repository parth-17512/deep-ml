import numpy as np


def find_leaky_features(X: np.ndarray, y: np.ndarray, threshold: float) -> list:
    """Column indices whose |correlation| with y is >= threshold.

    Args:
        X (np.ndarray): (n, p) feature matrix.
        y (np.ndarray): (n,) target.
        threshold (float): absolute-correlation cutoff.

    Returns:
        list[int]: ascending column indices.
    """
    y_centered = y - np.mean(y)
    norm = np.linalg.norm(y_centered)
    if norm == 0:
        return []
    leaky = []
    for i in range(X.shape[1]):
        col = X[:,i]
        col_centered = col - np.mean(col)
        col_norm = np.linalg.norm(col_centered)
        if col_norm== 0 :
             continue
        corr = np.dot(col_centered, y_centered)/(col_norm* norm)
        if abs(corr) >= threshold: leaky.append(int(i))
    return leaky
    


def is_affine_function_of(col: np.ndarray, y: np.ndarray) -> bool:
    """True when col == a + b * y to within a residual of 1e-9."""
    A= np.column_stack([np.ones_like(y),y])
    coeffs = np.linalg.lstsq(A , col , rcond = None)[0]
    pred = A @ coeffs
    return bool(np.sum((col - pred) **2 ) < 1e-9)