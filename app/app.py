from flask import Flask, render_template, request, redirect
import os, time, requests
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)

# ---- Config (env vars with sensible defaults) ----
DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "weather_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "postgres")

# Prefer env var for API key; fallback to your hardcoded key
API_KEY = os.getenv("OPENWEATHER_API_KEY", "f797ea5a303cb6a426c83d51de627aa6")

# ---- DB connection with retry (handles race with DB container) ----
def connect_db(retries=15, delay=2):
    last_err = None
    for _ in range(retries):
        try:
            conn = psycopg2.connect(
                host=DB_HOST,
                dbname=DB_NAME,
                user=DB_USER,
                password=DB_PASS,
            )
            conn.autocommit = True
            return conn
        except Exception as e:
            last_err = e
            time.sleep(delay)
    raise last_err

conn = connect_db()
cur = conn.cursor()

# ---- Create table if it doesn't exist ----
cur.execute("""
CREATE TABLE IF NOT EXISTS journal (
    id SERIAL PRIMARY KEY,
    city VARCHAR(80) NOT NULL,
    temperature REAL,
    description VARCHAR(120),
    entry_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
""")

# ---- Helpers ----
def fetch_weather(city: str):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather"
        params = {"q": city, "appid": API_KEY, "units": "metric"}
        resp = requests.get(url, params=params, timeout=8)
        if resp.status_code == 200:
            data = resp.json()
            temp = data.get("main", {}).get("temp")
            desc = (data.get("weather") or [{}])[0].get("description", "Unknown")
            return temp, desc, None
        else:
            return None, None, f"API error: {resp.status_code}"
    except Exception as e:
        return None, None, f"Request failed: {e}"

# ---- Routes ----
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        city = request.form.get("city", "").strip()
        if city:
            temp, desc, err = fetch_weather(city)
            # Insert even if temp is None—keeps a record of the attempt
            cur.execute(
                "INSERT INTO journal (city, temperature, description) VALUES (%s, %s, %s)",
                (city, temp, desc if not err else err),
            )
        return redirect("/")

    # List most recent first
    cur.execute("SELECT city, temperature, description, entry_date FROM journal ORDER BY id DESC;")
    entries = cur.fetchall()
    return render_template("index.html", entries=entries)

if __name__ == "__main__":
    # Flask inside container listens on 0.0.0.0:5000
    app.run(host="0.0.0.0", port=5000, debug=True)

