# 💻 Programming Language Popularity — StackOverflow Trends Analysis

> *Which programming languages are developers actually using — and how have their fortunes changed over time?*

A time-series data analysis project that tracks the popularity of 17 programming languages from the birth of Stack Overflow (2008) to present day, using post count as a proxy for developer adoption. Covers data wrangling, pivoting, multi-line charting, and rolling mean smoothing with **Pandas** and **Matplotlib**.

---

## 📌 Project Overview

Data is sourced from the [StackExchange Data Explorer](https://data.stackexchange.com/stackoverflow/query/675441/popular-programming-languages-per-over-time-eversql-com) — a live SQL query that counts monthly Stack Overflow posts tagged with each language. The dataset is reshaped from long format into a wide pivot table (`DATE × language`), then plotted as time-series line charts with smoothing to reveal long-term trends.

---

## 📂 Project Structure

```
Project 2/
├── 002 QueryResults.csv                               # StackExchange query result (raw data)
├── Project-2_Programming_Languages_(start).ipynb      # Full analysis notebook
├── Project-2_Programming_Languages_(start).slides.html  # Slide deck presentation
└── README.md
```

---

## 📊 Dataset

**Source**: [StackExchange Data Explorer](https://data.stackexchange.com/stackoverflow/query/675441/popular-programming-languages-per-over-time-eversql-com)

The SQL query behind the data:
```sql
SELECT dateadd(month, datediff(month, 0, q.CreationDate), 0) m,
       TagName,
       count(*)
FROM PostTags pt
JOIN Posts q ON q.Id = pt.PostId
JOIN Tags t  ON t.Id = pt.TagId
WHERE TagName IN ('java','c','c++','python','c#','javascript','assembly',
                  'php','perl','ruby','visual basic','swift','r',
                  'object-c','scratch','go','delphi')
  AND q.CreationDate < dateadd(month, datediff(month, 0, getdate()), 0)
GROUP BY dateadd(month, datediff(month, 0, q.CreationDate), 0), TagName
ORDER BY dateadd(month, datediff(month, 0, q.CreationDate), 0)
```

| Column | Description |
|---|---|
| `DATE` | Month of the posts (string → converted to datetime) |
| `TAG` | Programming language name |
| `POSTS` | Number of Stack Overflow posts that month |

**Languages tracked**: `java`, `python`, `javascript`, `c`, `c++`, `c#`, `php`, `r`, `ruby`, `swift`, `go`, `perl`, `assembly`, `visual basic`, `object-c`, `scratch`, `delphi`

---

## 🔍 Full Analysis Walkthrough

### 1. 📥 Data Loading

Loaded with custom column names (overriding the CSV header):

```python
df = pd.read_csv('002 QueryResults.csv', names=['DATE', 'TAG', 'POSTS'], header=0)
```

### 2. 🔎 Data Exploration

- `df.head()` / `df.tail()` — inspected first and last 5 rows
- `df.shape` — checked dimensions (rows × columns)
- `df.count()` — counted non-null entries per column

**Grouped summaries:**

```python
# Total posts per language (all time)
df.groupby('TAG').sum()

# Months with at least one entry per language
df.groupby('TAG').count()
```

Newer languages like Swift have fewer months of data since they didn't exist at Stack Overflow's launch.

### 3. 🧹 Data Cleaning — Date Conversion

The `DATE` column was stored as a string (`"2008-07-01 00:00:00"`). Inspected the type, then converted the whole column:

```python
type(df['DATE'][1])          # <class 'str'>
df.DATE = pd.to_datetime(df.DATE)
```

### 4. 🔄 Data Reshaping — Pivot Table

Converted from **long format** (one row per language per month) to **wide format** (one row per month, one column per language):

```python
reshaped_df = df.pivot(index='DATE', columns='TAG', values='POSTS')
reshaped_df.fillna(0, inplace=True)
```

The resulting DataFrame has dates as the index and each language as a column. `fillna(0)` handles months where a language had no posts (e.g., Swift before 2014). Verified no remaining NaNs:

```python
reshaped_df.isna().values.any()   # False
```

### 5. 📈 Data Visualisation

**Single language line chart** (Java):

```python
plt.figure(figsize=(16, 10))
plt.xticks(fontsize=14)
plt.yticks(fontsize=14)
plt.xlabel('Date', fontsize=16, color='r')
plt.ylabel('Number of Posts', fontsize=16, color='r')
plt.ylim(0, 35000)
plt.plot(reshaped_df.index, reshaped_df.java, 'g')
```

**Two languages on one chart** (Java + Python) using `fig.add_axes()`.

**All languages at once** — using a `for` loop over DataFrame columns:

```python
for column in reshaped_df.columns:
    plt.plot(reshaped_df.index, reshaped_df[column],
             linewidth=2, label=reshaped_df[column].name)
plt.legend(fontsize=16)
```

### 6. 📉 Rolling Mean — Smoothing Noisy Time Series

Monthly data is noisy (spikes, seasonal dips). A 6-month rolling window smooths out the noise to reveal the underlying trend:

```python
roll_df = reshaped_df.rolling(window=6).mean()

for column in roll_df.columns:
    plt.plot(roll_df.index, roll_df[column],
             linewidth=2, label=roll_df[column].name)
plt.legend(fontsize=16)
```

---

## 📈 Visualisations

| Chart | Description |
|---|---|
| Single Line Chart | Monthly post count for Java |
| Dual Line Chart | Java vs. Python on the same axes |
| Multi-Line Chart (raw) | All 17 languages, one line each, with legend |
| Multi-Line Chart (smoothed) | All 17 languages with 6-month rolling mean applied |

---

## 💡 Key Findings

- **Python** has shown the steepest growth trajectory, overtaking Java and becoming the most-posted language in recent years.
- **JavaScript** maintains a consistently high and stable volume of posts — the backbone of web development.
- **Java** peaked around 2013–2016 and has gradually declined relative to Python and JavaScript.
- **PHP, Perl, Ruby** show a clear downward trend, reflecting reduced adoption in modern stacks.
- **Go and Swift** are newer entries with growing but still modest post volumes.
- Rolling mean smoothing clearly reveals these multi-year trends that are hard to see in raw noisy monthly data.

---

## 🛠️ Technologies Used

| Library | Purpose |
|---|---|
| [Pandas](https://pandas.pydata.org/) | Data loading, groupby, pivot, datetime conversion, rolling mean |
| [Matplotlib](https://matplotlib.org/) | Line charts, multi-line plots, chart styling and legends |
| Jupyter Notebook | Interactive development and presentation |

---

## 🚀 How to Run

```bash
pip install pandas matplotlib jupyter
jupyter notebook "Project-2_Programming_Languages_(start).ipynb"
```

Or open `Project-2_Programming_Languages_(start).slides.html` in any browser — no installation required.

You can also refresh the data yourself by running the SQL query on [StackExchange Data Explorer](https://data.stackexchange.com/stackoverflow/query/675441/popular-programming-languages-per-over-time-eversql-com) and saving the result as `002 QueryResults.csv`.

---

## 📝 Skills Demonstrated

- Loading CSV files with **custom column names** overriding the header
- **Groupby aggregation** — `.sum()` and `.count()` to explore language reach and history
- **String → datetime conversion** with `pd.to_datetime()`
- **DataFrame pivoting** — reshaping from long to wide format with `.pivot()`
- **NaN handling** — `.fillna(0)` and `.isna().values.any()` validation
- **Multi-line time-series charts** using `for` loops over DataFrame columns
- **Rolling mean smoothing** with `.rolling(window=6).mean()` to remove noise and reveal trends
- Chart styling — figure size, font sizes, axis labels, y-limits, and legends
