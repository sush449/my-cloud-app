from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>My First Cloud App</h1><p>Name: Susmita Shah</p>"
