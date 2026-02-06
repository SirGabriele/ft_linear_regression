import pandas as pd


def assert_csv_content(data: pd.DataFrame | None) -> None:
    mileage_col_name, price_col_name = data.columns

    if mileage_col_name != "km" or price_col_name != "price":
        raise ValueError("Columns should be named km and price")

    nb_rows = data.shape[0]
    mileage_data = data[mileage_col_name].tolist()
    price_data = data[price_col_name].tolist()

    for i in range(nb_rows):
        row = data.iloc[i]
        if len(row.dropna()) != 2:
            raise ValueError(f"Row {i + 1} '{list(row)}' has wrong number of columns. Expected 2")
        try:
            float(mileage_data[i])
            float(price_data[i])
        except (TypeError, ValueError):
            raise ValueError(f"Wrong data type on row {i + 1} '{list(row)}'")
