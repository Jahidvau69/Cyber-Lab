from flask import Flask, request
from collections import defaultdict
import time

app = Flask(__name__)

requests = defaultdict(list)
LIMIT = 5
WINDOW = 10

@app.route("/")
def home():
    ip = request.remote_addr
    now = time.time()

    requests[ip] = [
        t for t in requests[ip]
        if now - t < WINDOW
    ]

    if len(requests[ip]) >= LIMIT:
        return "429 - Rate limit exceeded", 429

    requests[ip].append(now)
    return "CHEF SERVER: Access Granted", 200

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
