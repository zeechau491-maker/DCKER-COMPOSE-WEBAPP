from flask import Flask
import psycopg2
import os

app = Flask(__name__)

DATABASE_URL = os.getenv("DATABASE_URL")

@app.route("/")
def home():
return "Docker Compose DevOps App"

app.run(host="0.0.0.0", port=5000)
