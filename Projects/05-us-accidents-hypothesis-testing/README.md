# US Road Accidents: Visualization and Hypothesis Testing

Author: Surya Sasank Tadepalli.

## Goal

Find when, where and under what weather conditions US road accidents happen, and test whether differences in accident severity and conditions are statistically significant.

## Data

[US Accidents (2016 to 2023)](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents) on Kaggle. The first code cell downloads it with the Kaggle API and extracts `US_Accidents_March23.csv` (about 3 GB) into `data/`. It needs a Kaggle API token in `~/.kaggle/kaggle.json`; in Google Colab it asks you to upload one. The analysis keeps only 2021 records so it fits in memory.

## What the notebook covers

- Cleaning: dropping sparse columns, filling missing cities with the state's most common city, mean imputation, removing duplicates.
- Charts: accidents by state, city, hour, month, weekday and weather, with plotly, seaborn and a word cloud.
- Six hypothesis tests using t-tests, one-way ANOVA, chi-square and Kruskal-Wallis.

The full write-up is in `final_report.pdf`, and the slides are in `presentation.pptx`.

## Changes for portability

- Replaced the Colab-only cells (`files.upload()`, `!kaggle`, `!unzip`) with one Python cell that downloads the data when it is missing.
- `/content/...` paths changed to `data/...`.
- `df['City'].fillna(..., inplace=True)` changed to an assignment, which pandas 3 requires.

The notebook was statically checked but not re-executed here, because the 3 GB dataset is not stored in this repository.
