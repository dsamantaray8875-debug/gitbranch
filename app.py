from flask import Flask
import os windows

app = Flask(__name__)

@app.route("/differentline")
def hello():
    return "updated Flask sample application on azure hghapp service updated version-6"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="127.0.0.1", port=port, debug=False)

