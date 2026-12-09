# COVID-19 Exploratory Analysis

Author: Surya Sasank Tadepalli.

## Goal

Explore the spread of COVID-19 by country: cumulative and daily new infections, smoothing weekly reporting cycles, and estimating the infection rate over time.

## Data

Loaded directly from the [Johns Hopkins CSSE COVID-19 repository](https://github.com/CSSEGISandData/COVID-19) on GitHub (confirmed cases, recoveries and deaths time series), so no local data is needed.

## Methods

Aggregating provinces to countries, daily differences, 7-day rolling averages, normalizing by population, and comparing countries.

## Changes for current library versions

- `groupby(...).sum(numeric_only=True)` (pandas 3 otherwise concatenates the text columns).
- `fillna(method='pad')` replaced by `.ffill()`.

The notebook runs top to bottom with no errors.
