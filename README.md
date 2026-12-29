# CyberShield AI
AI-powered phishing and online fraud detection system.

## Features
- Message check: TF-IDF + Logistic Regression (machine learning)
- Link check: rule-based warning signs with reasons
- Risk score out of 100

## Run
    python -m venv venv
    venv\Scripts\activate        # Linux/Mac: source venv/bin/activate
    pip install -r requirements.txt
    flask --app app run --port 5001
Open http://127.0.0.1:5001

## Limitations
The bundled dataset has only 24 hand-written examples, for demonstration. Accuracy is not measured.
Link checking does not use machine learning or visit the site.

## Future work
Larger public dataset, accuracy report, ML model for links, browser extension.
