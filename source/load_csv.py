import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    try:
        data = pd.read_csv(path, usecols=[0, 1])
    except ValueError as e:
        print("ValueError:", e)
        return None
    except FileNotFoundError as e:
        print("FileNotFoundError:", e)
        return None
    except IsADirectoryError as e:
        print("IsADirectoryError:", e)
        return None
    except PermissionError as e:
        print("PermissionError:", e)
        return None
    except Exception as e:
        print("Unhandled exception:", str(e))
        return None

    return data