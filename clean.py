# Turns the raw file into a clean one that every later step uses
import pandas as pd

df = pd.read_csv("netflix_reviews.csv")
df = df.drop(columns=["userName"], errors="ignore")  # privacy
start = len(df)

# Remove repeated records and empty reviews
df = df.drop_duplicates(subset="reviewId")
df = df.dropna(subset=["content"])
df["content"] = df["content"].str.replace(r"\s+", " ", regex=True).str.strip()
df = df[df["content"] != ""]

# Hide email addresses and phone-like numbers typed inside reviews
df["content"] = df["content"].str.replace(r"\S+@\S+\.\w+", "[email]", regex=True)
df["content"] = df["content"].str.replace(r"\+?\d[\d\s-]{8,}\d", "[number]", regex=True)

# Real dates, and a month column for trends
df["at"] = pd.to_datetime(df["at"], errors="coerce")
df = df.dropna(subset=["at"])
df["month"] = df["at"].dt.strftime("%Y-%m")

# Short version number, e.g. 9.36.0
df["version"] = df["reviewCreatedVersion"].str.extract(r"^(\d+(?:\.\d+)+)", expand=False)
df["version"] = df["version"].fillna("Unknown")

# Very short reviews say too little to form a theme
df["word_count"] = df["content"].str.split().str.len()
df["use_for_themes"] = df["word_count"] >= 4

df = df.drop(columns=["reviewCreatedVersion", "appVersion"])
df.to_csv("data/reviews_clean.csv", index=False)

print("Removed rows:", start - len(df))
print("Clean rows:", len(df))
print("Usable for themes:", df["use_for_themes"].sum())
print("Date range:", df["at"].min(), "to", df["at"].max())
print("\nReviews per star rating:")
print(df["score"].value_counts().sort_index())