"""
CLI interaction: category + budget → top 3 recommendations.
Run: python cli.py
"""

from assistant import (
    REAL_AMAZON_DATASET_URL,
    available_categories,
    clean_products,
    load_products,
    recommend,
)


def main() -> None:
    try:
        df = clean_products(load_products(url=REAL_AMAZON_DATASET_URL))
        print("(Using real Amazon India dataset from the web.)\n")
    except Exception:
        df = clean_products(load_products())
        print("(Using local products.csv — download failed or offline.)\n")
    print("Sample of catalog:\n")
    print(df.head(), "\n")

    cats = available_categories(df)
    print("Categories:", ", ".join(cats))
    category = input("\nEnter category: ").strip()
    if not category:
        print("Category required.")
        return

    raw_budget = input("Enter max budget (number): ").strip()
    try:
        budget = float(raw_budget)
    except ValueError:
        print("Invalid budget.")
        return
    if budget < 0:
        print("Budget must be non-negative.")
        return

    top = recommend(df, category, budget, top_n=3)
    print("\n--- Top recommendations (by rating) ---")
    if top.empty:
        print("No products match this category and budget.")
    else:
        print(top.to_string(index=False))


if __name__ == "__main__":
    main()
