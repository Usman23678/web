from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Website pertama gue online </h1>"

if __name__== "_main_":
    app.run(host="0.0.0.0", port=10000)