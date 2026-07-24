# 🧱 LEGO Data Analysis

An exploratory data analysis of the LEGO dataset using **Polars** for high-performance data manipulation and **Matplotlib** for visualisation. This project uncovers trends across LEGO's 70+ year history — from colour palettes to set complexity and theme evolution.

---

## 📌 Project Overview

LEGO has been producing iconic interlocking brick sets since 1949. This project analyses three relational datasets (colours, sets, and themes) to answer key questions:

- How many unique colours does LEGO produce, and how many are transparent?
- How has the number of LEGO sets released per year grown over time?
- How has the number of unique themes changed year-on-year?
- Have LEGO sets become more complex (more parts) over the decades?
- Which LEGO themes have the most individual sets?

---

## 📂 Project Structure

```
Project 4/
├── data/
│   ├── colors.csv          # LEGO colour catalogue
│   ├── sets.csv            # All LEGO sets (1949–2021)
│   └── themes.csv          # LEGO theme definitions
├── Project-4-Lego_Analysis_for_Course.ipynb   # Main analysis notebook
├── Project-4-Lego_Analysis_for_Course.html    # Rendered HTML version
└── README.md
```

---

## 📊 Dataset

| File | Rows | Description |
|---|---|---|
| `colors.csv` | 135 | Colour id, name, hex code, transparency flag |
| `sets.csv` | 15,710 | Set number, name, year, theme id, number of parts |
| `themes.csv` | 596 | Theme id, name, parent theme id |

**Year range covered:** 1949 – 2021

---

## 🔍 Key Analyses

### 1. Colour Analysis
- Total unique colours produced by LEGO
- Split between transparent (`is_trans == 't'`) and opaque (`is_trans == 'f'`) colours using `.value_counts()` and `.group_by().len()`

### 2. Sets Released Per Year
- Grouped sets by year using `.group_by().agg()` to count releases
- Plotted as a **line chart** to visualise growth from the 1950s to 2020

### 3. Themes Per Year
- Counted unique `theme_id` values per year using `.n_unique()`
- Compared theme diversity growth against set volume using **dual-axis line chart**

### 4. Average Parts Per Set Over Time
- Computed the mean number of parts per year using `.mean()`
- Plotted as a **scatter chart** — reveals the dramatic increase in set complexity since the 1990s

### 5. Sets Per Theme (Top 10)
- Used `.value_counts()` on `theme_id` then joined with `themes.csv` via `.join()`
- Visualised as a **bar chart** to identify the most prolific LEGO themes

---

## 📈 Visualisations

| Chart | Description |
|---|---|
| Line Chart | Number of LEGO sets released per year |
| Dual-Axis Line Chart | Sets vs. unique themes per year |
| Scatter Plot | Average number of parts per set over time |
| Bar Chart | Top 10 LEGO themes by number of sets |

---

## 🛠️ Technologies Used

| Library | Purpose |
|---|---|
| [Polars](https://pola.rs/) | Fast DataFrame operations — filtering, grouping, joining, aggregation |
| [Matplotlib](https://matplotlib.org/) | Line charts, scatter plots, bar charts |
| Jupyter Notebook | Interactive development and presentation |

> **Note:** This project was originally written in Pandas and has been fully migrated to **Polars** for improved performance and modern API design.

---

## 🚀 How to Run

### Prerequisites

```bash
pip install polars matplotlib jupyter
```

### Launch the Notebook

```bash
jupyter notebook "Project-4-Lego_Analysis_for_Course.ipynb"
```

Or view the pre-rendered version by opening `Project-4-Lego_Analysis_for_Course.html` directly in any browser — no installation required.

---

## 💡 Key Pandas → Polars Changes

| Pandas | Polars |
|---|---|
| `pd.read_csv()` | `pl.read_csv()` |
| `df['col'].nunique()` | `df['col'].n_unique()` |
| `df.groupby().count()` | `df.group_by().len()` |
| `df.sort_values('col')` | `df.sort('col')` |
| `df[df['col'] == val]` | `df.filter(pl.col('col') == val)` |
| `df.groupby().agg({'col': pd.Series.mean})` | `df.group_by().agg(pl.col('col').mean())` |
| `df.rename(columns={...}, inplace=True)` | `df = df.rename({...})` |
| `pd.merge(df1, df2, on='id')` | `df1.join(df2, on='id', how='inner')` |

---

## 📝 Skills Demonstrated

- Relational data modelling with primary and foreign keys
- Data aggregation with `.group_by()` and `.agg()`
- Time-series visualisation with Matplotlib
- Dual-axis charts for comparing datasets at different scales
- DataFrame joining across multiple CSV files
- Migrating a full data science workflow from Pandas to Polars
