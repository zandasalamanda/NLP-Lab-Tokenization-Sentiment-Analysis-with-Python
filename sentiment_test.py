from textblob import TextBlob

# Test all the required sentences
test_sentences = [
    "I love sunny days!",
    "The movie was awful.",
    "It's okay, I guess.",
    "Oh great, another Monday. Just what I needed.",  # sarcastic
]

for text in test_sentences:
    blob = TextBlob(text)
    p = blob.sentiment.polarity
    s = blob.sentiment.subjectivity
    if p > 0:
        label = "Positive"
    elif p < 0:
        label = "Negative"
    else:
        label = "Neutral"
    print(f'"{text}"')
    print(f"  Polarity: {p:.4f}, Subjectivity: {s:.4f} → {label}")
    print()
