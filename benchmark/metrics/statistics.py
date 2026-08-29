import numpy as np


def calculate_metrics(values):

    return {
        "p50": np.percentile(values,50),
        "p95": np.percentile(values,95),
        "average": np.mean(values)
    }