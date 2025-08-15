# app.py
import streamlit as st
from datetime import datetime
from agent1_response import get_sentiment_and_reply
from agent2_visualization import generate_plot_from_dates

# Page config
st.set_page_config(page_title="SteamNoodles Feedback Agent", layout="wide")
st.title("🍜 SteamNoodles – Automated Feedback System")

# Tabs
tab1, tab2 = st.tabs(["📝 Respond to Review", "📈 View Sentiment Trends"])

# -----------------------------
# TAB 1: Feedback Response Agent
# -----------------------------
with tab1:
    st.header("Customer Feedback Response Agent")
    st.write("Enter a customer review to get an AI-generated response.")

    review = st.text_area(
        "Customer Review:",
        placeholder="The noodles were amazing, but the wait was too long..."
    )

    if st.button("Generate Response", key="response_btn"):
        if not review.strip():
            st.warning("Please enter a review before submitting.")
        else:
            with st.spinner("Analyzing sentiment and generating reply..."):
                try:
                    sentiment, reply = get_sentiment_and_reply(review)
                    st.success(f"**Sentiment Detected:** {sentiment}")
                    st.markdown(f"**Auto-Reply:**\n\n{reply}")
                except Exception as e:
                    st.error(f"Error generating response: {str(e)}")

# -----------------------------
# TAB 2: Sentiment Visualization Agent
# -----------------------------
with tab2:
    st.header("Sentiment Trend Analyzer")
    st.write("Select a date range to view daily sentiment trends.")

    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input(
            "Start Date",
            value=datetime(2025, 6, 1),
            min_value=datetime(2024, 1, 1),
            max_value=datetime(2025, 12, 31)
        )
    with col2:
        end_date = st.date_input(
            "End Date",
            value=datetime(2025, 6, 15),
            min_value=datetime(2024, 1, 1),
            max_value=datetime(2025, 12, 31)
        )

    if start_date > end_date:
        st.error("❗ Start date must be before or equal to end date.")
    else:
        if st.button("Generate Trend Plot", key="plot_btn"):
            with st.spinner("Loading data and generating plot..."):
                try:
                    fig = generate_plot_from_dates(start_date, end_date)
                    st.pyplot(fig)

                    fig.savefig("outputs/sentiment_trend.png", bbox_inches='tight')
                    st.info("✅ Plot saved to `outputs/sentiment_trend.png`")

                except Exception as e:
                    st.error(f"Error generating plot: {str(e)}")