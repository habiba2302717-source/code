# ❌ Example of insecure code — do NOT use in real projects

import sqlite3
from flask import Flask, request

app = Flask(__name__)

# SECURITY FLAW #1: hardcoded password
DB_PASSWORD = "root123"  # ❌ Never hardcode secrets

# SECURITY FLAW #2: SQL injection vulnerability
@app.route("/user")
def get_user():
    username = request.args.get("name")

    # ❌ Directly concatenating user input into SQL query
    query = "SELECT * FROM users WHERE username = '" + username + "';"

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    result = cursor.execute(query).fetchall()
    return str(result)
