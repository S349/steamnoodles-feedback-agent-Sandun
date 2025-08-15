# agent2_visualization.py
import pandas as pd
import matplotlib.pyplot as plt

def load_data():
    df = pd.read_csv("data/reviews.csv")
    df['date'] = pd.to_datetime(df['date'])
    return df

def generate_plot_from_dates(start_date, end_date):
    df = load_data()
    mask = (df['date'] >= pd.to_datetime(start_date)) & (df['date'] <= pd.to_datetime(end_date))
    filtered = df[mask]

    # Group by date and sentiment
    daily_counts = filtered.groupby([filtered['date'].dt.date, 'sentiment']).size().unstack(fill_value=0)

    # Plot
    fig, ax = plt.subplots(figsize=(10, 5))
    daily_counts.plot(kind='bar', ax=ax, color=['#2ca02c', '#d62728', '#7f7f7f'], alpha=0.8)
    ax.set_title(f"Daily Sentiment Trends: {start_date} to {end_date}")
    ax.set_xlabel("Date")
    ax.set_ylabel("Number of Reviews")
    ax.legend(["Positive", "Negative", "Neutral"])
    plt.xticks(rotation=45)
    plt.tight_layout()

    return fig