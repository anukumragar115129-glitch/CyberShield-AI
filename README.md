# ScamCheck

Checks links and SMS/email messages for scam signs and gives a score out of 100 with reasons.
It was earlier called CyberShield AI.
## Why i build this 
I developed ScamCheck to address the growing problem of online fraud, phishing links, and scam messages. The main objective of this project is to provide users with a simple and reliable way to identify potentially fraudulent SMS messages, emails, and URLs before they cause financial or personal harm.

This project combines automated scam detection and risk scoring to improve digital safety and create awareness about online threats. It also helped me gain practical experience in Python, machine learning, web application development, and cybersecurity.

## Run

    pip install -r requirements.txt
    flask --app app run --port 5001

Open http://127.0.0.1:5001

## Chrome extension

1. Keep the Flask app running.
2. Open `chrome://extensions` and turn on Developer mode.
3. Click "Load unpacked" and choose the `extension` folder.
4. Right-click a link and choose "Check with ScamCheck".

## Tests

    python -m pytest

## Model evaluation

Download the UCI SMS Spam Collection, put the `SMSSpamCollection` file in `data/`, then run `python evaluate.py`.
It tests on spam vs normal SMS, which is not the same as phishing.

## Limitations

The score is an estimate. A low score does not mean a link is safe.
