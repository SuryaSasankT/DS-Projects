# Netflix Titles: TMDB Score Regression

Author: Surya Sasank Tadepalli.

## Goal

Explore Netflix movies and shows and test whether a title's TMDB popularity predicts its TMDB score.

## Data

`data/titles.csv` and `data/credits.csv` (included), from the Kaggle Netflix TV Shows and Movies dataset.

## Results

A linear regression of TMDB score on TMDB popularity gives an RMSE of about 0.96 on a mean score of about 6.88, with R² about 0.01 (correlation about 0.10). Popularity explains almost none of the variation in score, so other features (genre, runtime, cast) would be needed.

## Changes for current library versions

- Windows paths (`datasets\...`) replaced with `data/...`.
- `DataFrame.corr(numeric_only=True)`.
- Added an R² cell and updated the conclusion to match the rerun.

The notebook runs top to bottom with no errors.
