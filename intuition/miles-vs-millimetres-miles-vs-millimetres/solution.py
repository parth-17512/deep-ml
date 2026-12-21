import numpy as np

def rescale(known, listings):
    mean = np.mean(known, axis=0)
    std = np.std(known, axis=0)

    std = np.where(std == 0, 1, std)

    return (known - mean) / std, (listings - mean) / std