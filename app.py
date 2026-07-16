from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    """Return basic information about the application."""
    return jsonify(
        {
            "application": "Junior DevOps CI/CD Project",
            "status": "running",
            "version": "1.0",
        }
    )


@app.route("/health")
def health():
    """Health endpoint used to verify that the application is available."""
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
