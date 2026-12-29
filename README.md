# App Review Insight Tool

A dashboard that turns thousands of app reviews into insights a product team can act on: rating trends, sentiment, top complaint and praise themes, changes after app updates, and an AI-written "what to fix first" summary.

## Problem

Popular apps receive thousands of reviews. Product teams cannot read them all, so important problems stay buried. This project analyses reviews automatically and shows what users are saying, what is getting worse, and what to fix first.

## Features

- Rating and sentiment trends over time
- Automatic grouping of reviews into themes (for example login problems, crashes, pricing)
- Top complaint and praise themes for each app and time period
- Comparison of sentiment before and after app versions
- Example reviews behind every theme, so each insight can be checked
- AI-generated summary and a prioritised "what to fix first" list

## Dataset

- **Source:** [dataset name and Kaggle link]
- **Size:** [number of reviews] reviews for [number of apps] apps
- **Columns used:** [review text, rating, date, app version, etc.]
- Only public data is used. No personal information is collected.

## Tech Stack

- Python, pandas, NumPy
- scikit-learn, [sentiment model name]
- [BERTopic or KMeans with embeddings] for topic grouping
- [LLM name] for theme names and summaries
- Streamlit for the dashboard

## Project Structure

```
app-review-insights/
├── data/               # raw and cleaned datasets
├── notebooks/          # exploration and experiments
├── src/
│   ├── cleaning.py     # data cleaning
│   ├── sentiment.py    # sentiment analysis
│   ├── topics.py       # topic grouping
│   └── summary.py      # AI summary generation
├── app.py              # Streamlit dashboard
├── requirements.txt
└── README.md
```

## How It Works

1. **Cleaning:** remove duplicates, empty and non-text reviews, fix dates, and normalise text.
2. **Sentiment analysis:** label each review positive, neutral or negative.
3. **Topic grouping:** convert reviews into embeddings and cluster similar ones into themes.
4. **AI layer:** the LLM names each theme and writes a short summary from the top example reviews. It only summarises findings from steps 2 and 3.
5. **Dashboard:** shows trends, themes, example reviews and the priority list.

## Setup and Run

```bash
git clone [your repository link]
cd app-review-insights
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

To use the AI summary feature, set your API key as an environment variable:

```bash
set [YOUR_API_KEY_NAME]=your_key_here
```

Never commit your API key to GitHub.

## Evaluation

To check how reliable the results are, I manually labelled [number] reviews and compared them with the model's output.

| Check | Result |
|---|---|
| Sentiment accuracy vs manual labels | [x%] |
| Theme quality (reviews fitting their theme, manually checked) | [x%] |
| AI summary: statements supported by example reviews | [x of y] |

## Key Findings

- [Finding 1, for example "Login problems were the top complaint in the 3 months after version X"]
- [Finding 2]
- [Finding 3]

## Limitations

- Reviews come from users who chose to write one, so they may not represent all users.
- Sentiment models can misread sarcasm and mixed reviews.
- Themes depend on the clustering settings and may need manual review.
- AI-written summaries can be wrong, so each insight links back to example reviews to check.
- [Add any limitation you actually found]

## Future Improvements

- Support more languages, including Hinglish
- Add live review collection from app stores
- Alert when a new complaint theme starts rising
- Compare competing apps side by side

## Author

[Your name], [college and course]
Developed during on-the-job training at Realskill.
