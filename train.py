from matplotlib import pyplot as plt

from source.estimate_price import estimate_price
from source.get_data import get_data
from source.gradient_descent import gradient_descent
from source.json_utils import write_values
from source.standardisation_utils import StandardScaler


def main():
    # Handles csv opening, parsing and returns data
    mileage_data, price_data = get_data()
    if mileage_data is None or price_data is None:
        return

    # Creates each feature's scaler
    mileage_scaler = StandardScaler(mileage_data)
    price_scaler = StandardScaler(price_data)

    # Standardises data
    standardised_mileage = mileage_scaler.standardise(mileage_data)
    standardised_price = price_scaler.standardise(price_data)

    # Trains and obtains theta0 and theta1 for standardised data
    theta0, theta1 = gradient_descent(standardised_mileage, standardised_price, max_iter=10_000, learning_rate=0.01)

    # Reverse the standardisation on theta0 and theta1
    theta1 = (price_scaler.std / mileage_scaler.std) * theta1
    theta0 = price_scaler.mean + price_scaler.std * theta0 - theta1 * mileage_scaler.mean

    estimation = estimate_price(mileage_data, theta0, theta1)

    # Outputs the trained values within the JSON file
    write_values({"theta0": theta0, "theta1": theta1})

    plt.scatter(mileage_data, price_data)
    plt.plot(mileage_data, estimation, c='r')
    plt.xlabel("Mileage")
    plt.ylabel("Price")
    plt.show()

if __name__ == '__main__':
    try:
        main()
    except Exception as err:
        print(err)
