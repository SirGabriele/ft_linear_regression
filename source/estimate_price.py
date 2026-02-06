import numpy


def estimate_price(mileage: numpy.ndarray, theta0: float, theta1: float) -> numpy.ndarray:
    return theta1 * mileage + theta0

def estimate_single_price(mileage: float, theta0: float, theta1: float) -> float:
    return theta1 * mileage + theta0