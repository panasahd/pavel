from flask import Flask, request, render_template_string, session
import sqlite3
import hashlib
import os

app = Flask(__name__)
app.secret_key = "secret123"  # Bug 1: Hardcoded secret key (security issue)

# Fixed: Using parameterized queries to prevent SQL injection
def get_user(username, password):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # Use parameterized query to prevent SQL injection
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()
    conn.close()
    return result

# Fixed: Efficient iterative implementation with O(n) time complexity
def fibonacci(n):
    if n <= 1:
        return n
    
    # Iterative approach for better performance
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()  # Bug 4: Weak hashing algorithm

def init_db():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password TEXT
        )
    ''')
    # Insert test user
    test_password = hash_password("admin123")
    cursor.execute("INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)", 
                   ("admin", test_password))
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return render_template_string('''
    <html>
    <body>
        <h1>Welcome to the Bug Demo App</h1>
        <p><a href="/login">Login</a></p>
        <p><a href="/fibonacci">Test Fibonacci</a></p>
    </body>
    </html>
    ''')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = hash_password(request.form['password'])
        user = get_user(username, password)
        
        if user:
            session['user'] = username
            return f"Welcome {username}!"
        else:
            return "Invalid credentials"
    
    return render_template_string('''
    <html>
    <body>
        <h2>Login</h2>
        <form method="post">
            Username: <input type="text" name="username"><br><br>
            Password: <input type="password" name="password"><br><br>
            <input type="submit" value="Login">
        </form>
    </body>
    </html>
    ''')

@app.route('/fibonacci')
def fib_test():
    n = request.args.get('n', 30, type=int)
    if n > 40:  # Bug 5: No proper input validation
        n = 40  # This doesn't prevent the performance issue
    
    result = fibonacci(n)
    return f"Fibonacci({n}) = {result}"

# Fixed: Added division by zero check
@app.route('/calculate')
def calculate():
    a = request.args.get('a', 0, type=int)
    b = request.args.get('b', 0, type=int)
    
    # Check for division by zero
    if b == 0:
        return "Error: Division by zero is not allowed", 400
    
    result = a / b
    return f"Result: {result}"

if __name__ == '__main__':
    init_db()
    app.run(debug=True)  # Bug 7: Debug mode in production