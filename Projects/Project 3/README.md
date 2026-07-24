# 🎬 Movie Budget vs. Box Office Revenue

> *Do bigger budgets guarantee bigger returns at the box office?*

An end-to-end data science project that takes messy real-world financial data through the full pipeline — **cleaning → exploration → visualisation → linear regression → prediction** — to uncover whether a film's production budget is a reliable predictor of its worldwide revenue.

---

## 📌 Project Overview

Data was scraped from [the-numbers.com](https://www.the-numbers.com/movie/budgets) on **May 1st, 2018**. The dataset is intentionally "dirty" — currency columns contain `$` signs and commas, dates are stored as strings, and some films had not yet been released at the time of collection. The project handles all of this before performing analysis.

A `LinearRegression` model from **scikit-learn** is trained separately on classic films (pre-1970) and modern films (1970+) to compare how well budget predicts revenue across different eras.

---

## 📂 Project Structure

```
Project 3/
├── cost_revenue_dirty.csv                              # Raw dataset (dirty — needs cleaning)
├── Project-3_Seaborn_and_Linear_Regression.ipynb      # Full analysis notebook
├── Project-3_Seaborn_and_Linear_Regression.slides.html  # Slide deck presentation
└── README.md
```

---

## 📊 Dataset

| Column | Raw Format | Cleaned Format |
|---|---|---|
| `Release_Date` | String (e.g. `"May 1, 2015"`) | `pd.Datetime` |
| `Movie` | String | String |
| `USD_Production_Budget` | `"$150,000,000"` | `float` |
| `USD_Worldwide_Gross` | `"$2,068,223,624"` | `float` |
| `USD_Domestic_Gross` | `"$652,270,625"` | `float` |

**Source**: [the-numbers.com](https://www.the-numbers.com/movie/budgets) — scraped **May 1st, 2018**

---

## 🔍 Full Analysis Walkthrough

### 1. 🧹 Data Cleaning

Stripped `$` and `,` from all currency columns and cast to `float`:

```python
data['USD_Production_Budget'] = data['USD_Production_Budget'] \
    .str.replace('$', '', regex=False) \
    .str.replace(',', '', regex=False) \
    .astype(float)
```

Converted `Release_Date` from string to datetime:

```python
data['Release_Date'] = pd.to_datetime(data['Release_Date'])
```

Checked for NaN values, duplicate rows, and data types.

---

### 2. 📈 Descriptive Statistics

Used `data.describe()` to surface:
- Average production budget and worldwide gross
- Minimum revenues (many films at $0)
- Whether the bottom 25% of films are profitable
- The highest-budget and highest-grossing films in the dataset

---

### 3. 🔎 Zero Revenue Investigation

Identified films with **$0 domestic revenue** and **$0 worldwide revenue**, sorted by budget to find high-spend flops.

Filtered international-only releases two ways:

```python
# Boolean mask
international_only = data[(data['USD_Worldwide_Gross'] != 0) & (data['USD_Domestic_Gross'] == 0)]

# Equivalent using .query()
international_only = data.query('USD_Worldwide_Gross != 0 and USD_Domestic_Gross == 0')
```

---

### 4. 🗓️ Unreleased Films Filter

Removed films that had not yet been released as of the scrape date (May 1st, 2018):

```python
scrape_date = pd.Timestamp('2018-5-1')
data_clean = data[data['Release_Date'] < scrape_date].copy()
```

---

### 5. 💸 Loss Analysis

Calculated what percentage of films failed to recoup their production budget worldwide:

```python
loss_films = data_clean[data_clean['USD_Production_Budget'] > data_clean['USD_Worldwide_Gross']]
pct_loss = len(loss_films) / len(data_clean) * 100
```

---

### 6. 🫧 Seaborn Bubble Charts

**Budget vs. Revenue** — bubble size and hue both encode worldwide gross:

```python
sns.scatterplot(data=data_clean,
                x='USD_Production_Budget',
                y='USD_Worldwide_Gross',
                hue='USD_Worldwide_Gross',
                size='USD_Worldwide_Gross',
                sizes=(1, 1000), alpha=0.6)
```

**Movie Releases Over Time** — x-axis is release date, bubble size encodes production budget.

---

### 7. 📅 Decade Conversion

Extracted years from a `DatetimeIndex` and used floor division to create a `Decade` column:

```python
dt_index = pd.DatetimeIndex(data_clean['Release_Date'])
data_clean['Decade'] = dt_index.year // 10 * 10
```

---

### 8. 🎞️ Old vs. New Films

Split the dataset at 1970:

```python
old_films = data_clean[data_clean['Decade'] <= 1960]   # pre-1970
new_films = data_clean[data_clean['Decade'] >= 1970]   # 1970 onwards
```

Identified the number of pre-1970 films and the most expensive classic film made.

---

### 9. 📉 Seaborn Regression Plots

Plotted scatter + regression line for both eras using `sns.regplot()`:

```python
sns.set_style('darkgrid')
sns.regplot(data=new_films,
            x='USD_Production_Budget',
            y='USD_Worldwide_Gross',
            scatter_kws={'alpha': 0.4, 'color': '#2f4b7c'},
            line_kws={'color': '#ff7c43'})
```

Custom styling: dark blue dots (`#2f4b7c`), orange regression line (`#ff7c43`), axes limited to remove negatives.

---

### 10. 🤖 scikit-learn Linear Regression

Fitted the model separately for new and old films:

$$\hat{\text{REVENUE}} = \theta_0 + \theta_1 \times \text{BUDGET}$$

```python
regression = LinearRegression()
regression.fit(new_films[['USD_Production_Budget']], new_films['USD_Worldwide_Gross'])

print(f'Intercept (θ₀): ${regression.intercept_:,.2f}')
print(f'Slope     (θ₁): {regression.coef_[0]:,.4f}')
print(f'R² Score:       {regression.score(X_new, y_new):.4f}')
```

Compared R² between old and new films — **new films show a significantly stronger linear relationship**.

---

### 11. 🔮 Prediction

Used the fitted model to predict revenue for any given budget:

```python
budget = 350_000_000
predicted = regression.predict([[budget]])

# Equivalent using the equation directly
predicted = regression.intercept_ + regression.coef_[0] * budget
```

---

## 📈 Visualisations

| Chart | Tool | Description |
|---|---|---|
| Bubble Chart (Budget vs Revenue) | Seaborn `scatterplot` | Hue + size both encode worldwide gross |
| Bubble Chart (Releases Over Time) | Seaborn `scatterplot` | X = release date, bubble = budget scale |
| Regression Plot — Old Films | Seaborn `regplot` | Linear fit for pre-1970 films |
| Regression Plot — New Films | Seaborn `regplot` | Linear fit for 1970+ films, better R² |

---

## 🛠️ Technologies Used

| Library | Version | Purpose |
|---|---|---|
| [Pandas](https://pandas.pydata.org/) | — | Data loading, cleaning, filtering, feature engineering |
| [Matplotlib](https://matplotlib.org/) | — | Base figure configuration |
| [Seaborn](https://seaborn.pydata.org/) | — | Bubble charts and regression plots |
| [scikit-learn](https://scikit-learn.org/) | — | `LinearRegression` — slope, intercept, R², prediction |
| Jupyter Notebook | — | Interactive analysis and presentation |

---

## 🚀 How to Run

```bash
pip install pandas matplotlib seaborn scikit-learn jupyter
jupyter notebook "Project-3_Seaborn_and_Linear_Regression.ipynb"
```

Or open `Project-3_Seaborn_and_Linear_Regression.slides.html` in any browser — no installation required.

---

## 💡 Key Findings

- A significant share of films **fail to recoup their production budget** worldwide.
- **New films (1970+)** show a much stronger positive correlation between budget and revenue than classic films, reflected in a higher R² score.
- The linear model for new films can estimate a revenue figure for any given budget — e.g. a **$350M budget** film produces a predictable expected return according to the regression line.
- High-budget films with $0 worldwide gross are outliers — many were unreleased at the time of data collection.

---

## 📝 Skills Demonstrated

- Real-world **data wrangling** — stripping currency symbols, datetime conversion, NaN and duplicate detection
- Multi-condition **DataFrame filtering** with boolean masks and `.query()`
- Feature engineering — year extraction and **decade bucketing** with floor division
- **Seaborn** advanced charts — bubble plots with multi-encoding and styled regression plots
- **scikit-learn** `LinearRegression` — fitting, extracting coefficients, R² interpretation
- **Predictive modelling** — using a trained model and the raw equation to make revenue estimates

## 🚀 How to Run

### Prerequisites

```bash
pip install pandas matplotlib seaborn scikit-learn jupyter
```

### Launch the Notebook

```bash
jupyter notebook "Project-3_Seaborn_and_Linear_Regression.ipynb"
```

Or open `Project-3_Seaborn_and_Linear_Regression.slides.html` in a browser to view the slide deck — no installation required.

---

## 💡 Key Findings

- **New films (1970+)** show a stronger and more consistent positive correlation between budget and revenue than older films.
- A significant number of films in the dataset **grossed $0** — many were unreleased at the time of data collection.
- The linear regression model explains a notable portion of revenue variance for modern films, confirming that **budget is a meaningful (but not sole) predictor of revenue**.
- Films with budgets below production cost represent a measurable fraction of all releases — not all big investments pay off.

---

## 📝 Skills Demonstrated

- Real-world **data cleaning** — handling currency strings, datetime conversion, duplicates, and NaNs
- Multi-condition **DataFrame filtering** with `.query()`
- Time-series feature engineering — extracting and bucketing years into decades
- **Seaborn** advanced charts — bubble plots and regression plots with custom styling
- **scikit-learn** linear regression — fitting, interpreting coefficients, and R²
- **Predictive modelling** — using a trained model to make revenue estimates
