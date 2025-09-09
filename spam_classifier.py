# spam_classifier.py
"""
Simple SMS Spam Classifier — Day 2 baseline
Run: python spam_classifier.py
Make sure dataset path: data/SMSSpamCollection
"""

import re
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
import pickle

DATA_PATH = Path("data") / "sms+spam+collection" / "SMSSpamCollection"
def load_data(path=DATA_PATH):
    df = pd.read_csv(path, sep='\t', names=['label', 'message'])
    return df

def clean_text(s):
    # basic cleaning: lowercase, remove non-alphanumeric (keep spaces)
    s = s.lower()
    s = re.sub(r'[^a-z0-9\s]', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s

def prepare(df, do_clean=True):
    if do_clean:
        df['message_clean'] = df['message'].astype(str).apply(clean_text)
    else:
        df['message_clean'] = df['message'].astype(str)
    # Map labels to 0/1
    df['label_num'] = df['label'].map({'ham': 0, 'spam': 1})
    return df

def plot_confusion(cm, classes=['ham','spam'], outfile="confusion_matrix.png"):
    plt.figure(figsize=(4,3))
    plt.imshow(cm, interpolation='nearest', cmap=plt.cm.Blues)
    plt.title('Confusion matrix')
    plt.colorbar()
    ticks = np.arange(len(classes))
    plt.xticks(ticks, classes)
    plt.yticks(ticks, classes)
    thresh = cm.max() / 2.
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            plt.text(j, i, cm[i, j],
                     horizontalalignment="center",
                     color="white" if cm[i, j] > thresh else "black")
    plt.ylabel('True label')
    plt.xlabel('Predicted label')
    plt.tight_layout()
    plt.savefig(outfile)
    print(f"Saved confusion matrix to {outfile}")
    plt.show()

def main():
    print("Loading data...")
    df = load_data()
    print("Total rows:", len(df))
    print(df['label'].value_counts(), "\n")  # distribution ham vs spam

    print("Preparing (cleaning) text...")
    df = prepare(df, do_clean=True)

    X = df['message_clean']
    y = df['label_num']

    # Stratified split keeps same ham/spam ratio
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y)

    print("Vectorizing text with CountVectorizer (baseline)...")
    vectorizer = CountVectorizer(stop_words='english', ngram_range=(1,2), max_df=0.95)
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    print("Training MultinomialNB...")
    model = MultinomialNB()
    model.fit(X_train_vec, y_train)

    print("Predicting on test set...")
    y_pred = model.predict(X_test_vec)

    acc = accuracy_score(y_test, y_pred)
    print(f"Accuracy: {acc:.4f}\n")
    print("Classification report:")
    print(classification_report(y_test, y_pred, target_names=['ham','spam']))

    cm = confusion_matrix(y_test, y_pred)
    print("Confusion matrix:\n", cm)
    plot_confusion(cm)

    # Save model + vectorizer
    with open("vectorizer.pkl", "wb") as f:
        pickle.dump(vectorizer, f)
    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)
    print("Saved vectorizer.pkl and model.pkl")

    # Quick interactive test loop
    print("\nTry your own messages (type 'exit' to stop):")
    while True:
        s = input("Message> ").strip()
        if s.lower() in ('exit', 'quit'):
            break
        s_clean = clean_text(s)
        v = vectorizer.transform([s_clean])
        p = model.predict(v)[0]
        prob = model.predict_proba(v).max()
        print(f"Prediction: {'spam' if p==1 else 'ham'} (confidence {prob:.2f})\n")

if __name__ == "__main__":
    main()
