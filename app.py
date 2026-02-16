from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
	tenant = os.getenv("TENANT","unknown")
	return f"Hello from {tenant}!"

if __name__ == "__main__":
	app.run(host="0.0.0.0",port=5000)