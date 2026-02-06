import numpy


def loss_function(estimation: numpy.ndarray, price: numpy.ndarray) -> float:
    m = len(estimation)
    return 1 / (2 * m) * sum((estimation - price) ** 2)