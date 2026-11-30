# app.py: the smallest Flask app worth deploying. No APIs, no keys, so it works on any free account.
# Run it on your laptop first: flask --app app run --debug
import platform
from datetime import datetime

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    now = datetime.now().strftime("%a %b %d, %I:%M %p")
    # platform.node() is the computer's name: on your laptop it's yours, on the server it's PythonAnywhere's
    return f"""
    <h1>Hello from a server</h1>
    <p>This page was made by Python running on <strong>{platform.node()}</strong>.</p>
    <p>The server's clock says {now}.</p>
    <p>Change this message, push, pull on the server, and reload to see it update.</p>
    """
