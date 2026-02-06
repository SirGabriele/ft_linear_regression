import numpy

from source.estimate_price import estimate_price
from source.get_data import get_data
from source.json_utils import read_values


def coef_determination(price: numpy.ndarray, estimation: numpy.ndarray) -> float:
    u = sum((price - estimation) ** 2)
    v = sum((price - numpy.mean(price)) ** 2)
    return 1 - (u / v)

def main():
    # Handles csv opening, parsing and returns data
    mileage_data, price_data = get_data()
    if mileage_data is None or price_data is None:
        return

    theta0, theta1 = read_values()

    estimation = estimate_price(mileage_data, theta0, theta1)
    val = coef_determination(price_data, estimation)
    print(f"The model has a precision of {val * 100:.2f}%")


if __name__ == '__main__':
    try:
        main()
    except Exception as err:
        print(err)