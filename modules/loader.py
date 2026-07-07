"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : loader.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Loads the raw sales dataset.
==============================================================
"""

import pandas as pd

from config import RAW_DATA_FILE


def load_dataset():
    """
    Load the raw sales dataset.

    Returns
    -------
    pandas.DataFrame
    """

    print("\n" + "=" * 60)
    print("LOADING DATASET")
    print("=" * 60)

    # Check whether the dataset exists
    if not RAW_DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found:\n{RAW_DATA_FILE}"
        )

    print("Dataset Found")

    # Load CSV
    df = pd.read_csv(RAW_DATA_FILE)

    print("Dataset Loaded Successfully")

    return df