"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : profiler.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Display dataset profile information.
==============================================================
"""

import pandas as pd


def profile_dataset(clean_df: pd.DataFrame):
    """
    Display basic dataset profile.
    """

    print("\n" + "=" * 60)
    print("DATASET PROFILE")
    print("=" * 60)

    print(f"Rows          : {clean_df.shape[0]}")
    print(f"Columns       : {clean_df.shape[1]}")
    print(f"Memory Usage  : {clean_df.memory_usage(deep=True).sum()/1024:.2f} KB")

    print("\nColumn Summary")
    print("-" * 60)

    for column in clean_df.columns:

        print(
            f"{column:<20}"
            f"{str(clean_df[column].dtype):<12}"
            f"Missing : {clean_df[column].isna().sum()}"
        )