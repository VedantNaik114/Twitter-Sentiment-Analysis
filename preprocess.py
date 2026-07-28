import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import sklearn
import re
import string

def clean_text(text):
    text = str(text)
    # lower
    text = text.lower()
    # URL remove
    text = re.sub(r"https\S+","",text)
    # remove @mentions
    text = re.sub(r"@\w+","",text)
    #remove hastags
    text = re.sub(r"#","",text)
    # remove punctuation
    text = text.translate(str.maketrans("","",string.punctuation))
    # remove emogis
    text = text.encode("ascii","ignore").decode()
    # remove numbers
    text = re.sub(r"\d+","",text)
    # tokenization
    tokens = word_tokenize(text)
    # Stopword removal
    stop_words = set(stopwords.words("english"))
    filtered_words = []
    for word in tokens:
        if word not in stop_words:
            filtered_words.append(word)
    # clean text 
    return " ".join(filtered_words)
