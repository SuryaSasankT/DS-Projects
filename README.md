# DS Projects

A collection of DS, machine learning and analytics projects. Each project is in its own folder under [`Projects/`](Projects) with a README that explains the goal, data, methods, results and how to run it.

| # | Project | Tools | Highlights |
|---|---------|-------|------------|
| 01 | [US Wildfires: cause and size prediction](Projects/01-us-wildfires-analysis) | pandas, scikit-learn, LightGBM, CatBoost, TensorFlow, folium | 1.88M wildfire records (1992 to 2015), EDA, maps, 10+ models |
| 02 | [US flight delay analysis with Spark](Projects/02-us-flight-delay-analysis-spark) | PySpark, Spark ML, seaborn | 2018 to 2022 flights, busiest and most delayed airports, delay regression |
| 03 | [Forest cover type classification](Projects/03-forest-cover-type-classification) | scikit-learn | 581k records, Random Forest 95.4% test accuracy |
| 04 | [IPL cricket SQL analysis](Projects/04-ipl-cricket-sql-analysis) | SQLite, SQL, pandas | 10 analytical SQL queries with charts |
| 05 | [US road accidents hypothesis testing](Projects/05-us-accidents-hypothesis-testing) | pandas, SciPy, plotly | 6 hypothesis tests (t-test, ANOVA, chi-square, Kruskal-Wallis) |
| 06 | [Data visualization practice](Projects/06-data-visualization-practice) | plotly, seaborn, XGBoost | Heart disease and insurance data, XGBoost 87% |
| 07 | [Netflix TMDB score regression](Projects/07-netflix-tmdb-score-regression) | pandas, scikit-learn | Predicting TMDB score from title data |
| 08 | [COVID-19 exploratory analysis](Projects/08-covid19-exploratory-analysis) | pandas, matplotlib | Infection curves and growth rate from JHU CSSE data |
| 09 | [Bucket sort algorithm](Projects/09-bucket-sort-algorithm) | Python | Implementation and complexity analysis |

## Setup

```bash
git clone https://github.com/SuryaSasankT/DS-Projects.git
cd DS-Projects
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Open a notebook from inside its own project folder, because data paths are relative to that folder (for example `data/heart.csv`).

Small datasets are included in each project's `data/` folder. Large datasets (wildfires, flights, US accidents) are not stored in the repository; each of those READMEs explains how to download them.

## Notes

- The notebooks were updated to run on current library versions (pandas 3, scikit-learn 1.9, XGBoost 3, plotly 7). Each README lists what was changed.
- Several projects were team projects; teammates are credited in each README.
