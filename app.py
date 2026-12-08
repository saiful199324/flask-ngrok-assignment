
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Welcome to My Python Web Application</h1>
    <p>My first Flask and ngrok assignment.</p>
    <p>Developed by Md. Saiful Islam</p>
    <a href="/about">About This Application</a>
    """


@app.route("/about")
def about():
    return """
    <h1>About This Application</h1>
    <p>This application is developed using Python Flask.</p>
    <p>It runs locally on port 5000.</p>
    <p>It can be exposed to the internet using ngrok.</p>
    <a href="/">Go Back to Home</a>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
