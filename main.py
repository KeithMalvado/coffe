from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Coffee Application Successfully Deployed!"

if __name__ == "__main__":
    app.run()
