"""
Smart E-commerce Assistant — load, clean, and recommend products with Pandas.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

# Real dataset: Amazon India products (cleaned), open CSV on GitHub.
# Columns mapped to: name, category, price, rating (price = discounted_price, INR).
REAL_AMAZON_DATASET_URL = (
    "https://raw.githubusercontent.com/wonderakwei/"
    "Product-Performance-Analysis-and-Recommendation-System/master/"
    "Amazon_Cleaned_Version_4.csv"
)


def _default_csv_path() -> Path:
    return Path(__file__).resolve().parent / "products.csv"


def load_products(
    path: str | Path | None = None,
    *,
    url: str | None = None,
) -> pd.DataFrame:
    if url is not None:
        return pd.read_csv(url)
    p = Path(path) if path is not None else _default_csv_path()
    return pd.read_csv(p)


def standardize_product_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize known schemas to columns: name, category, price, rating."""
    if {"name", "category", "price", "rating"}.issubset(df.columns):
        return df[["name", "category", "price", "rating"]].copy()
    if {"product_name", "category_1", "discounted_price", "rating"}.issubset(
        df.columns
    ):
        out = df[["product_name", "category_1", "discounted_price", "rating"]].copy()
        return out.rename(
            columns={
                "product_name": "name",
                "category_1": "category",
                "discounted_price": "price",
            }
        )
    raise ValueError(
        "Unknown columns; need either (name, category, price, rating) or "
        "(product_name, category_1, discounted_price, rating)."
    )


def clean_products(df: pd.DataFrame) -> pd.DataFrame:
    out = standardize_product_columns(df)
    out = out.dropna(subset=["name", "category", "price", "rating"])
    out = out.copy()
    out["price"] = pd.to_numeric(out["price"], errors="coerce")
    out = out.dropna(subset=["price"])
    out["rating"] = pd.to_numeric(out["rating"], errors="coerce")
    out = out.dropna(subset=["rating"])
    return out.reset_index(drop=True)


def recommend(
    df: pd.DataFrame,
    category: str,
    budget: float,
    top_n: int = 3,
) -> pd.DataFrame:
    cat = category.strip()
    filtered = df[
        (df["category"].str.strip().str.casefold() == cat.casefold())
        & (df["price"] <= budget)
    ]
    filtered = filtered.sort_values(by="rating", ascending=False)
    return filtered.head(top_n)


def available_categories(df: pd.DataFrame) -> list[str]:
    return sorted(df["category"].dropna().unique().tolist())
