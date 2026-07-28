import pickle
from preprocess import clean_text

model = pickle.load(open("Sentiment_model.pkl", "rb"))
tfidf = pickle.load(open("tfidf_vectorization.pkl", "rb"))

def predict_sentiment(tweet):
    # Preprocess 
    tweet = clean_text(tweet)
    # TF-IDF vector
    tweet_vector = tfidf.transform([tweet])
    # Predict sentiment
    prediction = model.predict(tweet_vector)[0]
    # Get prediction probabilities
    probability = model.predict_proba(tweet_vector)[0]
    confidence = round(max(probability) * 100, 2)
    # Convert label to text
    if prediction.lower() == "negative":
        sentiment = "Negative 😞"
    else:
        sentiment = "Positive 😄"
        
    return sentiment, confidence
