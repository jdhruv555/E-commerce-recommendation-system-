"""
Streamlit UI for the Smart E-commerce Assistant.
Uses a real Amazon India product dataset (CSV from GitHub).

Run: python -m streamlit run app.py
"""

import matplotlib.pyplot as plt
import streamlit as st

from assistant import REAL_AMAZON_DATASET_URL, clean_products, load_products, recommend


def _short_label(text: object, max_len: int = 42) -> str:
    s = str(text).strip()
    if len(s) <= max_len:
        return s
    return s[: max_len - 1] + "…"


def _try_style() -> None:
    for name in ("seaborn-v0_8-whitegrid", "seaborn-whitegrid", "ggplot"):
        try:
            plt.style.use(name)
            return
        except OSError:
            continue


@st.cache_data(show_spinner="Loading real product dataset…")
def load_catalog():
    raw = load_products(url=REAL_AMAZON_DATASET_URL)
    return clean_products(raw)


_try_style()

st.set_page_config(page_title="Smart E-commerce Assistant", layout="wide")
st.title("Smart E-commerce Assistant")
st.caption(
    "Real catalog: **Amazon India** products (open dataset on GitHub). "
    "Prices are **₹ (INR)**; recommendations use **discounted price** and **rating**."
)

try:
    df = load_catalog()
except Exception as e:
    st.error(
        "Could not download the dataset (network or URL issue). "
        "Check your connection or try again later."
    )
    st.exception(e)
    st.stop()

st.metric("Products in catalog", f"{len(df):,}")
with st.expander("Preview catalog"):
    st.dataframe(df.head(50), use_container_width=True)

st.subheader("Catalog charts (matplotlib)")
c1, c2 = st.columns(2)
with c1:
    fig, ax = plt.subplots(figsize=(6, 3.8))
    ax.hist(df["rating"], bins=16, range=(1.5, 5.5), color="#59A14F", edgecolor="white")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Count")
    ax.set_title("Rating distribution")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

with c2:
    counts = df["category"].value_counts().sort_values(ascending=True)
    fig, ax = plt.subplots(figsize=(6, 3.8))
    ax.barh(counts.index.astype(str), counts.values, color="#F28E2B")
    ax.set_xlabel("Products")
    ax.set_title("Products per category")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 4))
ax.scatter(df["price"], df["rating"], alpha=0.22, s=14, c="#4C78A8", edgecolors="none")
ax.set_xlabel("Price (₹)")
ax.set_ylabel("Rating")
ax.set_title("Price vs rating (all products)")
ax.set_xlim(left=0)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

price_by_cat = df.groupby("category", observed=True)["price"].mean().sort_values(ascending=True)
fig, ax = plt.subplots(figsize=(10, 4))
ax.barh(price_by_cat.index.astype(str), price_by_cat.values, color="#B279A2")
ax.set_xlabel("Average discounted price (₹)")
ax.set_title("Average price by category")
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.divider()
st.subheader("Recommendations")

col1, col2 = st.columns(2)
with col1:
    category = st.selectbox("Category", options=sorted(df["category"].unique()))
with col2:
    budget = st.number_input("Max budget (₹)", min_value=0.0, value=500.0, step=25.0)

top_n = st.slider("How many recommendations?", 1, 10, 3)

if st.button("Get recommendations", type="primary"):
    top = recommend(df, category, float(budget), top_n=top_n)
    if top.empty:
        st.warning("No products match this category and budget.")
    else:
        st.success(f"Top {len(top)} by rating (within budget)")
        st.dataframe(top.reset_index(drop=True), use_container_width=True)

        labels = top["name"].apply(_short_label)
        rc1, rc2 = st.columns(2)
        with rc1:
            fig, ax = plt.subplots(figsize=(6, max(2.5, 0.45 * len(top))))
            ax.barh(labels[::-1], top["rating"][::-1], color="#4C78A8")
            ax.set_xlabel("Rating")
            ax.set_title("Ratings of recommended products")
            ax.set_xlim(0, 5)
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
        with rc2:
            fig, ax = plt.subplots(figsize=(6, max(2.5, 0.45 * len(top))))
            ax.barh(labels[::-1], top["price"][::-1], color="#E15759")
            ax.set_xlabel("Price (₹)")
            ax.set_title("Prices of recommended products")
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

        fig, ax = plt.subplots(figsize=(7, 4))
        ax.scatter(top["price"], top["rating"], s=140, c="#4C78A8", edgecolors="white", linewidths=1.5, zorder=3)
        for _, row in top.iterrows():
            ax.annotate(
                _short_label(row["name"], 22),
                (row["price"], row["rating"]),
                textcoords="offset points",
                xytext=(6, 4),
                fontsize=8,
                alpha=0.9,
            )
        ax.set_xlabel("Price (₹)")
        ax.set_ylabel("Rating")
        ax.set_title("Recommended products: price vs rating")
        ax.set_xlim(left=0)
        ax.set_ylim(0, 5.5)
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

st.caption(
    f"Data source: [Amazon_Cleaned_Version_4.csv]({REAL_AMAZON_DATASET_URL}) "
    "(wonderakwei / Product-Performance-Analysis-and-Recommendation-System)."
)
