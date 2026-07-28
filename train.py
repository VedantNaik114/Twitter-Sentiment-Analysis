import pandas as pd
import sklearn
from preprocess import clean_text
from sklearn.feature_extraction.text import TfidfVectorizer 
import pickle

df = pd.read_csv("train_data_new.csv")

df["tweets"] = df["tweets"].apply(clean_text)

# Tweets
x = df["tweets"]

# Lable
y = df["sentiments"]

tfidf = TfidfVectorizer()
x = tfidf.fit_transform(x)

# split
from sklearn.model_selection import train_test_split
x_train , x_test , y_train , y_test = train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=42
)

from sklearn.linear_model import LogisticRegression
model = LogisticRegression()

model.fit(x_train,y_train)

print(model.score(x_test,y_test))

# Saving model and TFIDF Vectorization
pickle.dump(model,open("Sentiment_model.pkl","wb"))
pickle.dump(tfidf,open("tfidf_vectorization.pkl","wb"))

 