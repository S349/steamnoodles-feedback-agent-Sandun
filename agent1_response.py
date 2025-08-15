# agent1_response.py
from transformers import pipeline
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize models
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment-latest"
)

openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def interpret_label_with_llm(label, score):
    """Ask LLM to interpret what sentiment the label represents"""
    prompt = f"""
    A sentiment analysis model returned this result:
    Label: "{label}"
    Confidence Score: {score:.4f}

    What sentiment does this label represent?
    Respond with only one word: "positive", "negative", or "neutral"
    """

    response = openai_client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=10,
        temperature=0
    )

    sentiment = response.choices[0].message.content.strip().lower()
    return sentiment

def generate_reply(sentiment, review_text):
    """Generate a polite reply based on sentiment"""
    prompt = f"""
    You are a customer service assistant for a restaurant called SteamNoodles.
    Write a short, polite, and professional reply to this customer review:

    Review: "{review_text}"
    Sentiment: {sentiment}

    Reply:
    """

    response = openai_client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=100,
        temperature=0.7
    )

    return response.choices[0].message.content.strip()

def get_sentiment_and_reply(review_text):
    # Step 1: Get raw result from Hugging Face
    result = sentiment_pipeline(review_text)[0]
    label = result['label']
    score = result['score']

    # Step 2: Ask LLM to interpret label
    sentiment = interpret_label_with_llm(label, score)

    # Step 3: Generate reply
    reply = generate_reply(sentiment, review_text)

    return sentiment.capitalize(), reply