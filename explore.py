# First look at the raw review data
import pandas as pd

df = pd.read_csv("netflix_reviews.csv")

# Drop usernames straight away: we don't need personal information
df = df.drop(columns=["userName"], errors="ignore")

print("Rows and columns:", df.shape)

print("\nColumn types:")
print(df.dtypes)

print("\nMissing values per column:")
print(df.isna().sum())

print("\nFirst 5 rows:")
print(df.head().to_string(max_colwidth=60))