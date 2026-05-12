# data_processing/sentiment_analysis.py
from textblob import TextBlob

def analyze_sentiment(text):
    return TextBlob(text).sentiment.polarity

# Example
print(analyze_sentiment("Stock prices are going up!"))