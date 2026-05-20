import nltk
import textstat
from textblob import TextBlob

confidence_words = [
"led","implemented","designed","developed","achieved",
"delivered","managed","created","built","served",
"switched","assure"
]

def analyze_text_features(text):

    sentences = nltk.sent_tokenize(text)

    long_sentences = [s for s in sentences if len(s.split()) > 30]

    sentence_issue_count = len(long_sentences)

    readability_score = textstat.flesch_reading_ease(text)

    if readability_score > 60:
        readability_label = "Easy"
        readability_explanation = "The candidate communicates ideas very clearly using simple language."
    elif readability_score > 40:
        readability_label = "Moderate"
        readability_explanation = "The explanation is moderately complex but understandable."
    else:
        readability_label = "Complex"
        readability_explanation = "The explanation may be overly complicated for spoken communication."

    blob = TextBlob(text)
    sentiment_score = blob.sentiment.polarity

    if sentiment_score > 0:
        sentiment_label = "Positive"
        sentiment_explanation = "The candidate maintains a positive and confident tone."
    else:
        sentiment_label = "Neutral"
        sentiment_explanation = "The tone appears neutral."

    tokens = nltk.word_tokenize(text.lower())

    used_confidence = [w for w in tokens if w in confidence_words]

    return {
        "sentence_issues": sentence_issue_count,
        "readability": readability_label,
        "readability_explanation": readability_explanation,
        "sentiment": sentiment_label,
        "sentiment_score": round(sentiment_score,3),
        "confidence_words": len(set(used_confidence)),
        "confidence_list": list(set(used_confidence))
    }