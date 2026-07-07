"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : region_cleaner.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Correct Region values using State.
==============================================================
"""

from modules.logger import add_log


def clean_region(clean_df, cleaning_log):

    print("\n" + "=" * 60)
    print("REGION CLEANING")
    print("=" * 60)

    state_region_map = {
        "Maharashtra": "West",
        "Gujarat": "West",
        "Delhi": "North",
        "Karnataka": "South",
    }

    rows_updated = 0

    for state, region in state_region_map.items():

        mask = (
            clean_df["State"].eq(state)
            & clean_df["Region"].ne(region)
        )

        rows_updated += mask.sum()

        clean_df.loc[mask, "Region"] = region

    print(f"Rows Corrected : {rows_updated}")

    cleaning_log = add_log(
        cleaning_log,
        column_name="Region",
        action="Correct Region using State",
        rows_affected=int(rows_updated),
        status="Completed",
        remarks="Region corrected according to State."
    )

    print("✓ Region Cleaning Completed")

    return clean_df, cleaning_log