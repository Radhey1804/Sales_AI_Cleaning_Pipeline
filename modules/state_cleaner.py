"""
==============================================================
Project : Sales AI Cleaning Pipeline
File    : state_cleaner.py
Author  : Radhey Takale
Version : 1.0

Purpose:
    Correct State values using City.
==============================================================
"""

from modules.logger import add_log


def clean_state(clean_df, cleaning_log):

    print("\n" + "=" * 60)
    print("STATE CLEANING")
    print("=" * 60)

    city_state_map = {
        "Mumbai": "Maharashtra",
        "Pune": "Maharashtra",
        "Nagpur": "Maharashtra",

        "Ahmedabad": "Gujarat",
        "Surat": "Gujarat",
        "Vadodara": "Gujarat",

        "Delhi": "Delhi",

        "Bengaluru": "Karnataka",
        "Mysuru": "Karnataka",
    }

    rows_updated = 0

    for city, state in city_state_map.items():

        mask = (
            clean_df["City"].eq(city)
            & clean_df["State"].ne(state)
        )

        rows_updated += mask.sum()

        clean_df.loc[mask, "State"] = state

    print(f"Rows Corrected : {rows_updated}")

    cleaning_log = add_log(
        cleaning_log,
        column_name="State",
        action="Correct State using City",
        rows_affected=int(rows_updated),
        status="Completed",
        remarks="State corrected according to City."
    )

    print("✓ State Cleaning Completed")

    return clean_df, cleaning_log