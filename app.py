from flask import Flask, request
import logging
import os

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

@app.route("/")
def oauth_callback():
    code = request.args.get('code')
    if code:
        app.logger.info(f"OAuth code received: {code}")
        return f"OAuth code received: {code}"
    else:
        app.logger.info("No OAuth code received in the request")
        return "No OAuth code received"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8501))
    app.run(host="0.0.0.0", port=port)
