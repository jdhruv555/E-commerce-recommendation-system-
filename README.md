# Smart E-commerce Assistant

A small intelligent recommendation system built for data analysis coursework. It uses **Pandas** for loading and cleaning product data, rule-based filtering and sorting for recommendations, and **Streamlit** with **Matplotlib** for an interactive dashboard with exploratory charts.

## Overview

The application loads a real-world **Amazon India** product dataset from a public CSV on GitHub, standardizes columns to `name`, `category`, `price` (discounted price in INR), and `rating`, then lets users pick a **category** and **maximum budget**. Products within budget are sorted by **rating** (highest first) and the top *N* items are returned. The Streamlit interface adds catalog-level visualizations and per-request charts for the recommended set.

## Features

- **Data pipeline**: CSV load (URL or local file), missing-value handling, numeric coercion for price and rating.
- **Recommendations**: Filter by exact category match (case-insensitive) and `price <= budget`, sort by `rating` descending, take top *N*.
- **Streamlit UI**: Wide layout, metrics, data preview, Matplotlib figures for the full catalog and for each recommendation run.
- **CLI**: Optional command-line flow with `input()`; attempts the online dataset first and falls back to `products.csv` if the download fails.

## Dataset

Live mode uses **Amazon_Cleaned_Version_4.csv** from the repository [Product-Performance-Analysis-and-Recommendation-System](https://github.com/wonderakwei/Product-Performance-Analysis-and-Recommendation-System) (raw file [Amazon_Cleaned_Version_4.csv](https://raw.githubusercontent.com/wonderakwei/Product-Performance-Analysis-and-Recommendation-System/master/Amazon_Cleaned_Version_4.csv)). The assistant maps `product_name`, `category_1`, `discounted_price`, and `rating` to the internal schema. Offline demos can use the bundled `products.csv` sample.

## Architecture

```mermaid
flowchart LR
  A[CSV URL or local file] --> B[Pandas read_csv]
  B --> C[Standardize columns]
  C --> D[Clean: drop NA, numeric price and rating]
  D --> E[User: category and budget]
  E --> F[Filter and sort by rating]
  F --> G[Top N products]
  D --> H[Matplotlib catalog charts]
  G --> I[Matplotlib recommendation charts]
```

### Charts and graphs (Matplotlib)

| View | Description |
|------|-------------|
| Catalog | Histogram of **rating** distribution; horizontal bar chart of **product counts per category**; **scatter** of price vs rating for all products; horizontal bar chart of **average price by category**. |
| Recommendations | Horizontal bars for **rating** and **price** of selected items; **scatter** of price vs rating with short product labels. |

## Screenshots

### Application header and controls

![Smart E-commerce Assistant main view with dataset description, product count, and recommendation inputs](docs/images/ui-overview.png)

### Catalog charts (matplotlib)

![Histogram of rating distribution and horizontal bar chart of products per category](docs/images/catalog-charts.png)

### Recommendation results

![Top recommendations table with side-by-side horizontal bar charts for ratings and prices](docs/images/recommendations.png)

## Requirements

- Python 3.9 or newer recommended
- Dependencies: `pandas`, `streamlit`, `matplotlib` (see `requirements.txt`)

## Installation

```bash
git clone https://github.com/jdhruv555/E-commerce-recommendation-system-.git
cd E-commerce-recommendation-system-
python -m pip install -r requirements.txt
```

## Usage

**Streamlit (primary interface)**

```bash
python -m streamlit run app.py
```

Open the URL shown in the terminal (typically `http://localhost:8501`). Ensure network access on first run so the app can fetch the dataset, or rely on cached data after the first successful load.

**Command-line interface**

```bash
python cli.py
```

## Project structure

| Path | Role |
|------|------|
| `assistant.py` | Load CSV, standardize schema, clean data, `recommend()`, category listing |
| `app.py` | Streamlit app and Matplotlib figures |
| `cli.py` | Interactive CLI |
| `products.csv` | Small offline sample |
| `requirements.txt` | Python dependencies |
| `docs/images/` | UI screenshots for documentation |

## Attribution

- Course-style mini project: Pandas filtering, sorting, simple decision logic (top-*N* by rating under budget), optional Streamlit/CLI layer.
- Product data credit: wonderakwei et al., cleaned Amazon dataset linked above.

## License

Unless otherwise required by the upstream dataset terms, project code in this repository may be used for educational purposes. Verify license terms of any third-party data before redistribution.
