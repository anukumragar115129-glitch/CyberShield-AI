from flask import Flask, render_template, request

from detector import check_message, check_url

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    result, text, kind = None, "", "url"
    if request.method == "POST":
        kind = request.form.get("kind", "url")
        text = request.form.get("text", "").strip()
        if text:
            result = check_url(text) if kind == "url" else check_message(text)
    return render_template("index.html", result=result, text=text, kind=kind)


@app.post("/check")
def check():
    data = request.get_json(silent=True)
    link = data.get("url") if isinstance(data, dict) else None
    if not isinstance(link, str) or not link.strip():
        return {"error": "Send JSON like {\"url\": \"...\"}"}, 400
    return check_url(link)


if __name__ == "__main__":
    app.run()
