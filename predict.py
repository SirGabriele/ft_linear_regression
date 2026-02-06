from source.estimate_price import estimate_single_price
from source.get_data import get_data
from source.json_utils import read_values


def main():
    # Handles csv opening, parsing and returns data
    mileage_data, price_data = get_data()
    if mileage_data is None or price_data is None:
        return

    theta0, theta1 = read_values()

    print("Enter your mileage:")
    mileage = float(input())
    estimation = estimate_single_price(mileage, theta0, theta1)
    print(f"Estimation: {estimation}")


if __name__ == '__main__':
    try:
        main()
    except Exception as err:
        print(err)