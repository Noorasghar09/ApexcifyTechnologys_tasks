import pandas as pd
import string
import nltk
import spacy
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --- Setup ---
nltk.download("stopwords")
stop_words = set(stopwords.words("english"))
nlp = spacy.load("en_core_web_sm")

# --- Load dataset ---
df = pd.read_csv("climate_change_faqs.csv")

# --- Pair Q → A ---
faqs = []
for i in range(len(df) - 1):
    if df.iloc[i, 2] == "q" and df.iloc[i + 1, 2] == "a":
        question = str(df.iloc[i, 1])
        answer = str(df.iloc[i + 1, 1])
        faqs.append({"question": question, "answer": answer})

# --- Preprocessing function ---
def preprocess(text):
    doc = nlp(text.lower())
    tokens = [
        token.lemma_
        for token in doc
        if token.text not in string.punctuation and token.text not in stop_words
    ]
    return " ".join(tokens)

# --- Preprocess all FAQ questions ---
questions = [preprocess(f["question"]) for f in faqs]

# --- TF-IDF Vectorization ---
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(questions)

# --- Chatbot Response ---
def chatbot_response(user_query):
    query = preprocess(user_query)
    query_vec = vectorizer.transform([query])

    scores = cosine_similarity(query_vec, X).flatten()
    best_idx = scores.argmax()

    if scores[best_idx] > 0.3:  # similarity threshold
        return faqs[best_idx]["answer"]
    else:
        return "Sorry, I don’t know the answer to that."

# --- Run chatbot in console ---
if __name__ == "__main__":
    print("Climate Change FAQ Chatbot 🌍 (type 'exit' to quit)\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Bot: Goodbye! 🌱")
            break
        print("Bot:", chatbot_response(user_input))
