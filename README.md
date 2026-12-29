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
The accuracy below is for English SMS spam (UCI SMS Spam Collection), not for Indian phishing or UPI fraud.
ˇˇLink checking is rule-based and does not visit the site.

## Results
Test model trained on 80% of the UCI data and tested on the other 20%:

    Test messages: 1115
    Accuracy: 98.74 %
                  precision    recall  f1-score   support

             ham       0.99      1.00      0.99       966
            spam       0.97      0.93      0.95       149

        accuracy                           0.99      1115
       macro avg       0.98      0.96      0.97      1115
    weighted avg       0.99      0.99      0.99      1115

    [[962   4]
     [ 10 139]]

## Dataset
Almeida, T. & Hidalgo, J. (2011). SMS Spam Collection, UCI Machine Learning Repository.
Download the zip from https://archive.ics.uci.edu/dataset/228/sms+spam+collection
and put the SMSSpamCollection file in the data folder.

## Future work
Larger public dataset, accuracy report, ML model for links, browser extension.
---

## 📸 Application Screenshots

### 🛡️ CyberShield AI – Live Demo
![CyberShield Demo](screenshots/cybershield-demo.png)

### 🔍 Phishing Detection Result
![Detection Result](screenshots/result.png)

---

