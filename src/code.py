# Import packages
import pandas as pd
import wooldridge as woo
import statsmodels.api as sm
from linearmodels.iv import IV2SLS


# # 1. Load the 401(k) dataset
df = woo.data("401ksubs")

print("Dataset shape:")
print(df.shape)

# # Create a "data" folder next to code.py (if it doesn't already exist)

from pathlib import Path
import pandas as pd

def create_data(df: pd.DataFrame, data_dir: Path, filename: str = "401ksubs.csv"):
    """
    Save a DataFrame as a CSV file.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame to save.
    data_dir : Path
        Directory where the CSV will be stored.
    filename : str, optional
        Name of the CSV file.

    Returns
    -------
    Path
        Path to the saved CSV file.
    """
    data_dir.mkdir(parents=True, exist_ok=True)

    file_path = data_dir / filename
    df.to_csv(file_path, index=False)

    print(f"Saved to: {file_path}")

    return file_path


create_data(df=df, data_dir=Path(__file__).parent / "data")
