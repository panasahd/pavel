#!/usr/bin/env python3
"""
Flask web application with security vulnerabilities for demonstration.
"""

from flask import Flask, request, render_template_string, redirect, url_for, session
import sqlite3
import os
import hashlib
import pickle

app = Flask(__name__)
app.secret_key = 'super_secret_key_123'  # BUG 10: Weak secret key

# BUG 11: SQL injection vulnerability
def create_user_table():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password TEXT,
            email TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_user(username, password, email):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # BUG 11: SQL injection - direct string concatenation
    query = f"INSERT INTO users (username, password, email) VALUES ('{username}', '{password}', '{email}')"
    cursor.execute(query)
    conn.commit()
    conn.close()

def get_user(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # BUG 11 continuation: SQL injection in SELECT
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    return user

@app.route('/')
def index():
    return '''
    <h1>Vulnerable Web App</h1>
    <p><a href="/login">Login</a></p>
    <p><a href="/register">Register</a></p>
    <p><a href="/profile">Profile</a></p>
    <p><a href="/search">Search Users</a></p>
    '''

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']
        
        # BUG 12: No input validation or sanitization
        add_user(username, password, email)
        return redirect(url_for('login'))
    
    return '''
    <form method="POST">
        <input type="text" name="username" placeholder="Username"><br>
        <input type="password" name="password" placeholder="Password"><br>
        <input type="email" name="email" placeholder="Email"><br>
        <input type="submit" value="Register">
    </form>
    '''

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = get_user(username)
        if user and user[2] == password:  # BUG 13: Plain text password comparison
            session['user'] = username
            return redirect(url_for('profile'))
    
    return '''
    <form method="POST">
        <input type="text" name="username" placeholder="Username"><br>
        <input type="password" name="password" placeholder="Password"><br>
        <input type="submit" value="Login">
    </form>
    '''

@app.route('/profile')
def profile():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    # BUG 14: XSS vulnerability - user input rendered without escaping
    username = session['user']
    template = f'''
    <h1>Profile</h1>
    <p>Welcome, {username}!</p>
    <p><a href="/logout">Logout</a></p>
    '''
    return template

@app.route('/search')
def search():
    query = request.args.get('q', '')
    if query:
        # BUG 15: XSS vulnerability in search results
        results = f"<p>Search results for: {query}</p>"
        return results
    return '''
    <form method="GET">
        <input type="text" name="q" placeholder="Search...">
        <input type="submit" value="Search">
    </form>
    '''

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('index'))

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files['file']
        if file:
            # BUG 16: Path traversal vulnerability - no path validation
            filename = file.filename
            file.save(os.path.join('uploads', filename))
            return f'File {filename} uploaded successfully!'
    
    return '''
    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="file">
        <input type="submit" value="Upload">
    </form>
    '''

@app.route('/data')
def get_data():
    # BUG 17: Information disclosure - sensitive data exposed
    data = {
        'database_url': 'sqlite:///users.db',
        'secret_key': app.secret_key,
        'admin_password': 'admin123',
        'api_keys': ['key1', 'key2', 'key3']
    }
    return data

if __name__ == '__main__':
    create_user_table()
    os.makedirs('uploads', exist_ok=True)
    app.run(debug=True, host='0.0.0.0')  # BUG 18: Debug mode in production