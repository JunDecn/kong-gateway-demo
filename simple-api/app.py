from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/hello")
def hello():
    return jsonify(message="hello from simple-api")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
