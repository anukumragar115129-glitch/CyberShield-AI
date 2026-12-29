# 🛡️ CyberShield AI
### AI-Powered Phishing & Fraud Detection for Links and Messages

CyberShield AI is a web-based security tool designed to help users assess potentially suspicious website links and SMS/email messages before trusting them. It combines visible rule-based indicators with a machine-learning estimate to present an easy-to-understand risk score.

> **Safety note:** Risk scores are estimates, not guarantees. Never share passwords, OTPs, PINs, or banking details in response to an unsolicited message.

---

## ✨ Project Highlights

- **Two analysis modes:** website links and SMS/email messages.
- **Risk scoring:** displays a score out of 100 with a Low, Suspicious, or High Risk result.
- **Link checks:** highlights indicators such as missing HTTPS, unusual hyphen patterns, and bait-style words.
- **Message checks:** identifies risky terms (for example, requests involving OTP or verification) and displays a model-based similarity estimate.
- **Visual feedback:** colour-coded result cards and a progress bar make the assessment easy to understand.
- **Web interface:** simple, dark-themed interface built for quick checks.

## 🧰 Technology

| Area | Technology / approach |
|---|---|
| Backend | Python, Flask |
| Machine learning | scikit-learn (Logistic Regression appears in the project runtime output) |
| Frontend | HTML, CSS, JavaScript |
| Version control | Git and GitHub |

*Confirm exact versions and additional libraries from your `requirements.txt` before publishing.*

## 🧪 Demonstration & Test Results

The following examples were tested in the running local web application:

| Input example | Result shown | Main indicator |
|---|---:|---|
| “Your KYC expired, share OTP now” | **High Risk — 82/100** | Risky terms: `otp`, `kyc` |
| `http://paypal-login-security.example.com` | **Suspicious — 50/100** | No HTTPS, hyphens, bait-style wording |
| “Congratulations! You won a free iPhone…” | **High Risk — 100/100** | Risky term: `verify`; high model similarity |
| Routine meeting reminder | **Low Risk — 6/100** | Low model similarity |

These are demonstration results from the supplied screenshots, not a formal accuracy benchmark. A low score does not prove that a link or message is safe.

## 🖼️ Screenshots

### Application interface
![CyberShield AI homepage](screenshots/app-homepage.png)

### Website link analysis — Suspicious (50/100)
![Suspicious website link result](screenshots/website-suspicious-50.png)

### Message analysis — High Risk (82/100)
![KYC and OTP message high-risk result](screenshots/message-high-risk-82.png)

### Message analysis — High Risk (100/100)
![Prize scam message high-risk result](screenshots/message-high-risk-100.png)

### Message analysis — Low Risk (6/100)
![Routine message low-risk result](screenshots/message-low-risk-6.png)

### GitHub deployment / push evidence
![GitHub push and terminal evidence](screenshots/github-terminal-push.png)

## 🚀 Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/anukumragar115129-glitch/CyberShield-AI.git
   cd CyberShield-AI
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the Flask application:

   ```bash
   flask --app app run --port 5001
   ```

5. Open `http://127.0.0.1:5001` in your browser.

*If your repository uses a different entry point or dependency file, adjust these commands to match the files committed to GitHub.*

## 🧭 How It Works

1. Select **Website link** or **SMS or email message**.
2. Paste the link or message into the input area.
3. Select **Check now**.
4. Review the risk category, score, progress bar, and listed indicators.
5. Use the result as a warning signal and independently verify the sender or website through an official channel.

## ⚠️ Limitations & Responsible Use

- The score is an estimate and can produce false positives or false negatives.
- HTTPS alone does not mean a website is trustworthy.
- Attackers can change wording, domains, and techniques to evade detection.
- Do not use the tool as the only basis for financial, identity, or security decisions.
- Avoid submitting real personal, financial, or confidential information during testing.

## 🔮 Possible Future Improvements

- Expand and regularly refresh the labelled phishing/scam dataset.
- Evaluate precision, recall, F1-score, and confusion matrix on a held-out test set.
- Add URL reputation and domain-age checks using trusted threat-intelligence sources.
- Add multilingual message analysis and explainable feature summaries.
- Add automated unit tests, input validation, and deployment configuration.

## 👨‍💻 Repository

**GitHub:** https://github.com/anukumragar115129-glitch/CyberShield-AI

---

**Project:** CyberShield AI  
**Category:** Cybersecurity / Machine Learning / Web Application  
**Status:** Demonstration build completed and pushed to GitHub
