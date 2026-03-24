from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>🚀 Flask + Docker App</h1>
    <p>Welcome Sahil 👋</p>
    <p>Current Time: {}</p>
    <a href="/about">Go to About Page</a>
    """.format(datetime.now())

@app.route("/about")
def about():
    return """
    <h2>About This App</h2>
    <p>This is your first Dockerized Flask project 💡</p>
    <a href="/">Go Back</a>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)