# Understanding US Wildfires: Cause and Size Prediction

Team: Surya Sasank Tadepalli, Kemidi, Madasu, Pothinindi.

## Goal

Use 24 years of US wildfire records to find when, where and why fires start, and build models that predict a fire's cause and size from information known at discovery time.

## Data

[1.88 Million US Wildfires](https://www.kaggle.com/datasets/rtatman/188-million-us-wildfires) (FPA FOD, 1992 to 2015, US Forest Service), an SQLite database of about 800 MB.

1. Download `FPA_FOD_20170508.sqlite` from Kaggle.
2. Put it in `data/` so the path is `data/FPA_FOD_20170508.sqlite`.
3. Run `python prepare_eda_data.py` to build `data/new_fires_data.csv` for the EDA notebook.

## Files

| File | What it does |
|------|--------------|
| `wildfire_cause_prediction.ipynb` | Loads the database, cleans it (dates, durations, missing counties and causes), EDA, then classification and regression models |
| `wildfire_eda_and_maps.ipynb` | Fires by year, month, weekday, season, state, region and county, plus folium maps |
| `prepare_eda_data.py` | Builds the 18-column EDA dataset from the database |
| `presentation.pptx` | Final presentation |
| `literature_survey.docx` | Literature survey |

## Methods

- Cleaning: Julian dates to calendar dates, fire duration from discovery and containment dates, mode imputation of county and cause within state groups, outlier removal on duration.
- Models: Random Forest, Logistic Regression, Gradient Boosting, KNN, Decision Tree, AdaBoost, LightGBM, CatBoost and a small neural network (TensorFlow) for cause; Linear, Ridge, ElasticNet, Decision Tree and Gradient Boosting regression for size and duration.

## Results

- Random Forest predicts the fire cause (13 classes) with about 60% accuracy using year, day of year, size, latitude, longitude and duration. Logistic Regression reaches about 53%.

Some saved model outputs in `wildfire_cause_prediction.ipynb` came from an earlier run where cells were executed out of order. Run the notebook top to bottom for numbers that are comparable across models.

## Changes for current library versions

- Relative data paths (`data/...`) in place of local and teammate machine paths.
- `DataFrame.corr(numeric_only=True)`; column `fillna` assigned back instead of `inplace=True`.
- `mean_squared_error(..., squared=False)` (removed in scikit-learn 1.6) replaced by `np.sqrt(mean_squared_error(...))`.
- `model.predict_classes` (removed in TensorFlow 2.6) replaced by `np.argmax(model.predict(...), axis=1)`; the network now trains on the encoded target.
- Boxplot grids size themselves to the number of columns (fixed an IndexError).
- EDA notebook: fixed the region bar chart (`barplot` was undefined) and the county charts (labels pushed the figure to 31 million pixels).

The notebooks were statically checked but not re-executed here, because the database is not stored in this repository.
