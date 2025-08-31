import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    
    arr = np.array(list)
    mat = arr.reshape(3,3)

    mean = [
        mat.mean(axis=0).tolist(),
        mat.mean(axis=1).tolist(),
        mat.mean().item()
    ]

    variance = [
        mat.var(axis=0).tolist(),
        mat.var(axis=1).tolist(),
        mat.var().item()
    ]

    std = [
        mat.std(axis=0).tolist(),
        mat.std(axis=1).tolist(),
        mat.std().item()
    ]

    matMax = [
        mat.max(axis=0).tolist(),
        mat.max(axis=1).tolist(),
        int(mat.max())
    ]

    matMin = [
        mat.min(axis=0).tolist(),
        mat.min(axis=1).tolist(),
        int(mat.min())
    ]

    matSum = [
        mat.sum(axis=0).tolist(),
        mat.sum(axis=1).tolist(),
        int(mat.sum())
    ]

    calculations = {
        'mean' : mean,
        'variance' : variance,
        'standard deviation' : std,
        'max' : matMax,
        'min' : matMin,
        'sum' : matSum
    }

    return calculations