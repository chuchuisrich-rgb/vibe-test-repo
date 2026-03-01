from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route('/user')
def get_user():
    user_id = request.args.get('id')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # VULNERABILITY: String formatting for SQL queries
    query = "SELECT * FROM users WHERE id = %s" % user_id
    cursor.execute(query)
    
    return str(cursor.fetchone())
