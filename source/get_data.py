import numpy
import pandas as pd

from source.assert_csv_content import assert_csv_content
from source.load_csv import load


def get_data() -> tuple[numpy.ndarray, numpy.ndarray] | tuple[None, None]:
    # Loads the csv content
    data: pd.DataFrame | None = load('dataset/data.csv')
    if data is None:
        return None, None

    # Asserts that the csv content is properly formatted. If anything is wrong, an error is raised
    assert_csv_content(data)

    mileage_col_name, price_col_name = data.columns

    return data[mileage_col_name].to_numpy(), data[price_col_name].to_numpy()