# Data Visualization and Modeling Practice

Author: Surya Sasank Tadepalli.

Three datasets, each with EDA, a model and an interpretation.

| Dataset | Question | Model | Result |
|---------|----------|-------|--------|
| Heart failure (`data/heart.csv`) | Can we predict heart disease? | XGBoost classifier | 87% accuracy, ROC AUC 0.934 |
| Health insurance (`data/insurance.csv`) | What drives medical charges? | Linear regression on smoker, children, BMI x age | R² 0.725; smoking correlates 0.79 with charges |
| Breast cancer (scikit-learn built-in) | Malignant or benign? | Logistic regression | 95.6% accuracy, ROC AUC 0.998 |

## Changes for current library versions

- XGBoost 2+: `early_stopping_rounds` moved to the constructor; `use_label_encoder` removed.
- plotly 7 removed `figure_factory.create_distplot`, so distribution plots use a small `kde_figure` helper (scipy KDE + plotly).
- `DataFrame.corr(numeric_only=True)`; relative `data/` paths.
- The conclusion text was updated to match the rerun results.

The notebook runs top to bottom with no errors.
