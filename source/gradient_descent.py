import numpy

from source.estimate_price import estimate_price
from source.loss_function import loss_function


def update_theta0(learning_rate: float, error: numpy.ndarray) -> float:
    m = len(error)
    return learning_rate * (1 / m) * sum(error)

def update_theta1(learning_rate: float, error: numpy.ndarray, mileage: numpy.ndarray) -> float:
    m = len(error)
    return learning_rate * (1 / m) * sum(error * mileage)

def gradient_descent(mileage: numpy.ndarray, price: numpy.ndarray, max_iter: int, learning_rate: float) -> tuple[float, float]:
    tmp_theta0: float = 0
    tmp_theta1: float = 0
    theta0: float = 0
    theta1: float = 0

    previous_loss: float = float('inf')

    for i in range(max_iter):
        previous_estimation = estimate_price(mileage, tmp_theta0, tmp_theta1)
        error = previous_estimation - price

        tmp_theta0 -= update_theta0(learning_rate, error)
        tmp_theta1 -= update_theta1(learning_rate, error, mileage)
        theta0 = tmp_theta0
        theta1 = tmp_theta1

        # Performs estimation and loss calculation with newly updates parameters
        current_estimation = estimate_price(mileage, theta0, theta1)
        current_loss = loss_function(current_estimation, price)

        # The converging point has been exceeded, the previous parameters produced the lowest possible loss
        if previous_loss < current_loss:
            break
        previous_loss = current_loss

    return theta0, theta1