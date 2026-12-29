# Looks for patterns in ratings over time and across app versions
import pandas as pd
import plotly.express as px

df = pd.read_csv("data/reviews_clean.csv", parse_dates=["at"])
df["year"] = df["at"].dt.year
df["low_rating"] = df["score"] <= 2

# Volume, average rating and share of 1-2 star reviews per year
yearly = df.groupby("year").agg(
    reviews=("score", "size"),
    avg_rating=("score", "mean"),
    low_share=("low_rating", "mean"),
)
print(yearly.round(2))

# Same for app versions, only where there are enough reviews to trust
versions = df[df["version"] != "Unknown"].groupby("version").agg(
    reviews=("score", "size"),
    avg_rating=("score", "mean"),
    first_seen=("at", "min"),
)
versions = versions[versions["reviews"] >= 500]
print("\nWorst rated versions:")
print(versions.sort_values("avg_rating").head(8).round(2))

# Monthly trend chart
monthly = df.groupby("month", as_index=False)["score"].mean()
px.line(monthly, x="month", y="score", title="Average rating by month").show()