from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

with open("data/SMSSpamCollection", encoding="utf-8") as f:
    rows = [line.split("\t", 1) for line in f.read().splitlines()]
text = [t for _, t in rows]
label = [int(l == "spam") for l, _ in rows]

x_train, x_test, y_train, y_test = train_test_split(
    text, label, test_size=0.2, random_state=42, stratify=label)
model = make_pipeline(TfidfVectorizer(ngram_range=(1, 2)),
                      LogisticRegression(C=10, class_weight="balanced"))
model.fit(x_train, y_train)
pred = model.predict(x_test)

print("Test messages:", len(y_test))
print("Accuracy:", round(accuracy_score(y_test, pred) * 100, 2), "%")
print(classification_report(y_test, pred, target_names=["ham", "spam"]))
print(confusion_matrix(y_test, pred))
