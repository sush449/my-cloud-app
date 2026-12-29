from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>My Cloud App - Wrong version</h1><p>Name: Susmita Shah</p><a href='/about'>About</a>"

@app.route("/about")
def about():
    return "<h1>About</h1><p>This app runs on Render, a PaaS cloud.</p>"
