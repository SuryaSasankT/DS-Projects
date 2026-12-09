# US Flight Delay Analysis with Apache Spark

Team: Sangam, Surya Sasank Tadepalli, Paladugula.

![Architecture](architecture.png)

## Goal

Process five years of US domestic flight records with PySpark to find the busiest and most delayed airports and airlines, and predict departure delay.

## Data

[Flight Delay Dataset 2018 to 2022](https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022) on Kaggle. The first code cell downloads the zip with the Kaggle API and extracts `Combined_Flights_2018.csv` to `Combined_Flights_2022.csv` into `data/` (about 6 GB). It needs a Kaggle API token in `~/.kaggle/kaggle.json`; in Google Colab it asks you to upload one.

Spark needs Java 8 or later.

## What the notebook covers

- Loading CSVs into Spark DataFrames, merging years, filtering to major airports, casting types.
- Trips and delays by airline, cancellations over time (calendar heatmap with calmap).
- Spark SQL questions: most departures (ORD), most arrivals (ATL), busiest airport (ORD), most departure delays (DEN), most arrival delays (ATL).
- Spark ML pipelines (VectorAssembler, StringIndexer, OneHotEncoder) with Linear Regression and Decision Tree regression for delay minutes, Logistic Regression, Decision Tree and Random Forest classifiers, cross-validation, and a prediction for a chosen airline, airport and date.

## Results

The delay regressions reach an RMSE of about 19 to 21 minutes with R² near zero, so the available schedule features explain very little of the variation in delay. Weather and upstream delay data would be needed for useful predictions.

## Changes for portability

- Replaced the Colab-only cells (`files.upload()`, `!kaggle`, `!unzip`) with one Python cell that downloads the data when it is missing and works locally or in Colab.
- `/content/...` paths changed to `data/...`.
- Package installs moved to the repository's `requirements.txt`.

The notebook was statically checked but not re-executed here, because the 6 GB dataset is not stored in this repository.
