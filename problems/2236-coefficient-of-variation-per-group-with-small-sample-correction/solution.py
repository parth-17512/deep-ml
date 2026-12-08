import numpy as np

def grouped_cv(values, groups):
    grouped = {}
    result = {}

    for value, group in zip(values, groups):
        grouped.setdefault(group, []).append(value)

    for group, data in grouped.items():
        n = len(data)
        mean = np.mean(data)

        if n < 2 or mean == 0:
            result[group] = None
        else:
            std = np.std(data, ddof=1)
            result[group] = float((1 + 1 / (4 * n)) * std / abs(mean))

    return result