from flask import Flask, jsonify
import os

app = Flask(__name__)

# simple in-memory counter (Railway restarts reset it – that's OK for learning)
counter = 0

@app.route("/")
def home():
    global counter
    counter += 1
    return f"""
    <h1>🚀 Railway App is Live!</h1>
    <p>Visitor count: <b>{counter}</b></p>
    <p>Try <a href="/api/count">/api/count</a></p>
    """

@app.route("/api/count")
def api_count():
    return jsonify({
        "visitors": counter,
        "status": "running on railway"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))