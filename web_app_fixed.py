#!/usr/bin/env python3
"""
Fixed Flask web application with security vulnerabilities resolved.
"""

from flask import Flask, request, render_template_string, redirect, url_for, session, escape
import sqlite3
import os
import hashlib
import secrets
import re
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

app = Flask(__name__)
# FIXED: Use strong secret key
app.secret_key = secrets.token_hex(32)

# FIXED: SQL injection prevention using parameterized queries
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
    # FIXED: Use parameterized query to prevent SQL injection
    hashed_password = generate_password_hash(password)
    cursor.execute(
        "INSERT INTO users (username, password, email) VALUES (?, ?, ?)",
        (username, hashed_password, email)
    )
    conn.commit()
    conn.close()

def get_user(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # FIXED: Use parameterized query to prevent SQL injection
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    return user

def validate_input(data, max_length=50):
    """Validate and sanitize input data."""
    # FIXED: Input validation and sanitization
    if not data or len(data) > max_length:
        return False
    # Only allow alphanumeric characters, spaces, and basic punctuation
    if not re.match(r'^[a-zA-Z0-9\s@._-]+$', data):
        return False
    return True

@app.route('/')
def index():
    return '''
    <h1>Secure Web App</h1>
    <p><a href="/login">Login</a></p>
    <p><a href="/register">Register</a></p>
    <p><a href="/profile">Profile</a></p>
    <p><a href="/search">Search Users</a></p>
    '''

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        email = request.form.get('email', '').strip()
        
        # FIXED: Input validation
        if not validate_input(username) or not validate_input(email):
            return "Invalid input data", 400
        
        if len(password) < 8:
            return "Password must be at least 8 characters long", 400
        
        try:
            add_user(username, password, email)
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            return "Username already exists", 400
    
    return '''
    <form method="POST">
        <input type="text" name="username" placeholder="Username" maxlength="50"><br>
        <input type="password" name="password" placeholder="Password" minlength="8"><br>
        <input type="email" name="email" placeholder="Email" maxlength="50"><br>
        <input type="submit" value="Register">
    </form>
    '''

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        if not validate_input(username):
            return "Invalid username", 400
        
        user = get_user(username)
        # FIXED: Secure password comparison using hash checking
        if user and check_password_hash(user[2], password):
            session['user'] = username
            return redirect(url_for('profile'))
        else:
            return "Invalid credentials", 401
    
    return '''
    <form method="POST">
        <input type="text" name="username" placeholder="Username" maxlength="50"><br>
        <input type="password" name="password" placeholder="Password"><br>
        <input type="submit" value="Login">
    </form>
    '''

@app.route('/profile')
def profile():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    # FIXED: XSS prevention - escape user input
    username = escape(session['user'])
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
        # FIXED: XSS prevention - escape search query
        escaped_query = escape(query)
        results = f"<p>Search results for: {escaped_query}</p>"
        return results
    return '''
    <form method="GET">
        <input type="text" name="q" placeholder="Search..." maxlength="50">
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
        if 'file' not in request.files:
            return "No file provided", 400
        
        file = request.files['file']
        if file.filename == '':
            return "No file selected", 400
        
        # FIXED: Path traversal prevention
        filename = secure_filename(file.filename)
        if not filename:
            return "Invalid filename", 400
        
        # FIXED: Validate file extension
        allowed_extensions = {'.txt', '.pdf', '.png', '.jpg', '.jpeg', '.gif'}
        file_ext = os.path.splitext(filename)[1].lower()
        if file_ext not in allowed_extensions:
            return "File type not allowed", 400
        
        # FIXED: Secure file path
        upload_dir = os.path.join(os.getcwd(), 'uploads')
        os.makedirs(upload_dir, exist_ok=True)
        
        file_path = os.path.join(upload_dir, filename)
        
        # FIXED: Prevent directory traversal
        if not os.path.abspath(file_path).startswith(os.path.abspath(upload_dir)):
            return "Invalid file path", 400
        
        file.save(file_path)
        return f'File {escape(filename)} uploaded successfully!'
    
    return '''
    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="file" accept=".txt,.pdf,.png,.jpg,.jpeg,.gif">
        <input type="submit" value="Upload">
    </form>
    '''

@app.route('/data')
def get_data():
    # FIXED: Remove sensitive data exposure
    if 'user' not in session:
        return "Unauthorized", 401
    
    # Only return non-sensitive data
    data = {
        'status': 'ok',
        'user': session['user']
    }
    return data

if __name__ == '__main__':
    create_user_table()
    os.makedirs('uploads', exist_ok=True)
    # FIXED: Disable debug mode in production
    app.run(debug=False, host='127.0.0.1')  # Use localhost instead of 0.0.0.0