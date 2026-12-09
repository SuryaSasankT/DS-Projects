# Forest Cover Type Classification

Team: Surya Sasank Tadepalli, Yeswanth Kumar Gajula.

## Goal

Predict which of 7 forest cover types covers a 30 m x 30 m patch of Roosevelt National Forest (Colorado) from cartographic data such as elevation, slope, distance to water and roads, and soil type.

## Data

[UCI Covertype](https://archive.ics.uci.edu/dataset/31/covertype): 581,012 rows, 54 features. A compressed copy is included at `data/covtype.data.gz`; the notebook downloads it from UCI if that file is missing.

## Methods

EDA, train/test split, then Random Forest, Decision Tree and Logistic Regression, and a grid search over Random Forest settings.

## Results (test set)

| Model | Accuracy |
|-------|----------|
| Random Forest | 95.4% |
| Random Forest, tuned (200 trees, entropy, max depth 30) | 95.3% |
| Decision Tree | 93.1% |
| Logistic Regression | 59.2% |

Per-class precision for the tuned model is 0.91 or higher on every class.

## Changes for current library versions

- Grid search now runs on a 20,000-row stratified sample (set `RUN_FULL_GRID = True` for the full search, which takes hours) and drops the invalid `oob_score` with `bootstrap=False` combinations.
- The best parameters and the precision chart are computed from the models instead of being typed in by hand.
- `n_jobs=-1` for the Random Forests; local data file with UCI fallback.

The notebook runs top to bottom with no errors (about 5 minutes on 2 CPUs).
