# data_collection/fetch_tweets.py
import tweepy

# Initialize API with your credentials
auth = tweepy.OAuthHandler('API_KEY', 'API_SECRET')
auth.set_access_token('ACCESS_TOKEN', 'ACCESS_SECRET')
api = tweepy.API(auth)

def fetch_tweets(keyword, count=100):
    tweets = api.search_tweets(q=keyword, count=count, lang='en')
    return [{"text": tweet.text, "user": tweet.user.screen_name} for tweet in tweets]

if __name__ == "__main__":
    tweets = fetch_tweets('stock market', 200)
    print(tweets)