from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "IPO_Dataset_50_Row_Buyer_Preview.csv"
df = pd.read_csv(SOURCE, dtype={"CIK": "string"})
df["Filing Date"] = pd.to_datetime(df["Filing Date"], errors="coerce")
df = df.dropna(subset=["Filing Date"]).copy()

year_counts = df["Filing Date"].dt.year.value_counts().sort_index()
industry_counts = df["SEC Industry Group"].value_counts().sort_values(ascending=False)

def save_bar_chart(series, title, xlabel, ylabel, stem, horizontal=False):
    fig, ax = plt.subplots(figsize=(11, 6))
    series.plot(kind="barh" if horizontal else "bar", ax=ax)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(axis="x" if horizontal else "y", alpha=0.25)
    if not horizontal:
        ax.tick_params(axis="x", rotation=45)
    fig.text(0.01, 0.01, "Preview-only sample; not representative of all SEC filings.", fontsize=8)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(ROOT / f"{stem}.png", dpi=180)
    fig.savefig(ROOT / f"{stem}.svg")
    plt.close(fig)

save_bar_chart(
    year_counts, "Recent IPO Preview — Filing Records by Year",
    "Preview records", "Filing year", "ipo_filings_by_year"
)
save_bar_chart(
    industry_counts.sort_values(), "Recent IPO Preview — SEC Industry Groups",
    "Preview records", "SEC Industry Group", "ipo_industry_group_distribution",
    horizontal=True
)
year_counts.rename_axis("Filing Year").reset_index(name="Preview Record Count").to_csv(
    ROOT / "ipo_preview_year_counts.csv", index=False
)
industry_counts.rename_axis("SEC Industry Group").reset_index(name="Preview Record Count").to_csv(
    ROOT / "ipo_preview_industry_counts.csv", index=False
)
print(f"Processed {len(df)} preview rows.")
print("Generated two SVG charts, two PNG charts, and two CSV summary tables in", ROOT)
