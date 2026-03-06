from flask import Flask, render_template_string
import requests
import os

app = Flask(__name__)
BACKEND_URL = os.environ.get("BACKEND_URL", "http://backend-service:5001")

HTML = """
<!DOCTYPE html>
<html>
<head><title>Crypto Price Tracker</title></head>
<body>
  <h1>Crypto Price Tracker</h1>
  <form action="/fetch" method="post">
    <button type="submit">Fetch Prices</button>
  </form>
  {% if result %}
    <p>BITCOIN: ${{ result.price }} - Saved to database: {{ result.saved }}</p>
  {% endif %}
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML)

@app.route("/fetch", methods=["POST"])
def fetch():
    try:
        resp = requests.get(f"{BACKEND_URL}/prices")
        data = resp.json()
        result = {"price": data["bitcoin"], "saved": str(data["saved"]).lower()}
    except Exception as e:
        result = {"price": "Error", "saved": "false"}
    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)