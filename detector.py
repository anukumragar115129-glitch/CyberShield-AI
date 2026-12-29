import csv
import ipaddress
import re
from pathlib import Path
from urllib.parse import urlparse

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

DATA = Path(__file__).parent / "data" / "messages.csv"


def train():
    with open(DATA, encoding="utf-8") as f:
        rows = [(r["text"], int(r["label"])) for r in csv.DictReader(f)]
    big = DATA.parent / "SMSSpamCollection"
    if big.exists():
        lines = big.read_text(encoding="utf-8").splitlines()
        rows = rows * 20 + [(t, int(l == "spam")) for l, t in (x.split("\t", 1) for x in lines)]
    model = make_pipeline(TfidfVectorizer(ngram_range=(1, 2)),
                          LogisticRegression(C=10, class_weight="balanced"))
    model.fit([t for t, _ in rows], [y for _, y in rows])
    return model


MODEL = train()


def verdict(score):
    if score >= 60:
        return "High risk"
    if score >= 30:
        return "Suspicious"
    return "Low risk"


def check_message(text):
    score = round(MODEL.predict_proba([text])[0][1] * 100)
    words = ["otp", "urgent", "verify", "blocked", "lottery", "fee", "password", "pin", "kyc"]
    found = [w for w in words if re.search(rf"\b{w}\b", text.lower())]
    reasons = [f"Contains risky words: {', '.join(found)}"] if found else []
    reasons.append(f"AI model estimate: {score}% similar to scam messages")
    return {"score": score, "verdict": verdict(score), "reasons": reasons}


def check_url(url):
    url = url.strip()
    if "://" not in url:
        url = "http://" + url
    try:
        parsed = urlparse(url)
        host = parsed.hostname or ""
    except ValueError:
        parsed, host = None, ""
    if not host:
        return {"score": 0, "verdict": "Invalid link", "reasons": ["Enter a full web address"]}

    try:
        ipaddress.ip_address(host)
        is_ip = True
    except ValueError:
        is_ip = False

    rules = [
        (parsed.scheme != "https", 15, "Does not use HTTPS"),
        (is_ip, 40, "Uses an IP address instead of a domain name"),
        ("@" in parsed.netloc, 35, "Has '@', which can hide the real destination"),
        (not is_ip and host.count(".") >= 3, 20, "Too many subdomains"),
        (host.count("-") >= 2, 15, "Many hyphens in the domain"),
        (len(url) > 75, 10, "Very long link"),
        (host.endswith((".xyz", ".top", ".tk", ".click", ".zip")), 25, "Domain ending often abused"),
        (bool(re.search(r"login|verify|secure|update|kyc|reward", url.lower())), 20, "Bait words in link"),
        ("xn--" in host, 30, "Look-alike characters in domain"),
    ]
    hits = [(points, why) for matched, points, why in rules if matched]
    score = min(100, sum(p for p, _ in hits))
    reasons = [why for _, why in hits] or ["No common warning signs found"]
    return {"score": score, "verdict": verdict(score), "reasons": reasons}
