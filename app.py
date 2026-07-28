from flask import Flask, render_template, request
from predict import predict_sentiment

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    sentiment = None
    confidence = None
    tweet = ""

    if request.method == "POST":

        tweet = request.form["tweet"]

        sentiment, confidence = predict_sentiment(tweet)

    return render_template(
        "index.html",
        sentiment=sentiment,
        confidence=confidence,
        tweet=tweet
    )


if __name__ == "__main__":
    app.run(debug=True)