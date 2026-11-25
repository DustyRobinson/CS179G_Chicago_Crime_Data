import os
from flask import Flask, render_template
from dotenv import load_dotenv

# Load your custom env filename
load_dotenv("web_interface.env")

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/categories")
def categories():
    # Temporary placeholder until we build the Categories page next
    return "<h2>Categories Page Coming Next</h2><p><a href='/'>Back to Home</a></p>"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)