"""Build data/new_fires_data.csv for wildfire_eda_and_maps.ipynb.

Reads the Fires table of the FPA FOD wildfire database (data/FPA_FOD_20170508.sqlite)
and keeps the 18 columns the EDA notebook uses. Rows without a county FIPS code or a
cause are dropped, matching how the team prepared the file during the project.

Usage:
    python prepare_eda_data.py
"""
import sqlite3
from pathlib import Path

import numpy as np
import pandas as pd

DB = Path("data/FPA_FOD_20170508.sqlite")
OUT = Path("data/new_fires_data.csv")

COLUMNS = [
    "FIRE_YEAR", "DISCOVERY_DATE", "DISCOVERY_DOY", "DISCOVERY_TIME",
    "STAT_CAUSE_CODE", "STAT_CAUSE_DESCR", "FIRE_SIZE", "FIRE_SIZE_CLASS",
    "LATITUDE", "LONGITUDE", "OWNER_CODE", "OWNER_DESCR", "STATE",
    "FIPS_CODE", "FIPS_NAME", "CONT_DATE", "CONT_TIME",
]


def julian_to_datetime(day, hhmm):
    """Combine a Julian day number and an HHMM string into a timestamp."""
    date = pd.to_datetime(day - 2440587.5, unit="D").dt.normalize()
    hhmm = pd.to_numeric(hhmm, errors="coerce")
    minutes = (hhmm // 100) * 60 + (hhmm % 100)
    return date + pd.to_timedelta(minutes.fillna(0), unit="m")


def main():
    if not DB.exists():
        raise SystemExit(f"{DB} not found. Download the database first (see README).")
    with sqlite3.connect(DB) as conn:
        df = pd.read_sql(f"SELECT {', '.join(COLUMNS)} FROM Fires", conn)

    df = df.dropna(subset=["FIPS_CODE", "STAT_CAUSE_DESCR"])
    df["FIPS_CODE"] = pd.to_numeric(df["FIPS_CODE"], errors="coerce")
    df = df.dropna(subset=["FIPS_CODE"])
    df["FIPS_CODE"] = df["FIPS_CODE"].astype(int)

    start = julian_to_datetime(df["DISCOVERY_DATE"], df["DISCOVERY_TIME"])
    end = julian_to_datetime(df["CONT_DATE"], df["CONT_TIME"])
    hours = (end - start).dt.total_seconds() / 3600
    df["DURATION_TIME_HRS"] = hours.where(hours >= 0, np.nan)

    df["DISCOVERY_DATE"] = start.dt.strftime("%Y-%m-%d")
    df["DISCOVERY_MONTH"] = start.dt.month
    df["DISCOVERY_DOW"] = start.dt.weekday
    df = df.drop(columns=["CONT_DATE", "CONT_TIME"])

    OUT.parent.mkdir(exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"Wrote {OUT} with {len(df):,} rows and {df.shape[1]} columns")


if __name__ == "__main__":
    main()
