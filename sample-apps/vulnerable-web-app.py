"""
Vulnerable Web Application for Security Testing
==============================================

Simple Flask application dengan intentional vulnerabilities
untuk demonstrasi security testing techniques.

WARNING: Aplikasi ini memiliki vulnerabilities yang disengaja
dan TIDAK boleh di-deploy ke production environment!
"""

from flask import Flask, request, render_template_string, session, jsonify, redirect
import sqlite3
import hashlib
import os
from functools import wraps

app = Flask(__name__)
app.secret_key = 'weak_secret_key_123'  # Intentionally weak

# Initialize database
def init_db():
    conn = sqlite3.connect('vulnerable_app.db')
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            email TEXT
        )
    ''')
    
    # Products table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL,
            description TEXT,
            category TEXT
        )
    ''')
    
    # Comments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER,
            username TEXT,
            comment TEXT,
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    ''')
    
    # Insert default data
    cursor.execute("INSERT OR IGNORE INTO users (username, password, role, email) VALUES (?, ?, ?, ?)",
                   ('admin', 'admin123', 'admin', 'admin@example.com'))
    cursor.execute("INSERT OR IGNORE INTO users (username, password, role, email) VALUES (?, ?, ?, ?)",
                   ('user1', 'password', 'user', 'user1@example.com'))
    cursor.execute("INSERT OR IGNORE INTO users (username, password, role, email) VALUES (?, ?, ?, ?)",
                   ('test', 'test123', 'user', 'test@example.com'))
    
    cursor.execute("INSERT OR IGNORE INTO products (name, price, description, category) VALUES (?, ?, ?, ?)",
                   ('Laptop', 999.99, 'High-performance laptop', 'electronics'))
    cursor.execute("INSERT OR IGNORE INTO products (name, price, description, category) VALUES (?, ?, ?, ?)",
                   ('Phone', 599.99, 'Smartphone with advanced features', 'electronics'))
    cursor.execute("INSERT OR IGNORE INTO products (name, price, description, category) VALUES (?, ?, ?, ?)",
                   ('Book', 29.99, 'Programming tutorial book', 'books'))
    
    conn.commit()
    conn.close()

def get_db():
    return sqlite3.connect('vulnerable_app.db')

def require_login(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated_function

def require_admin(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'role' not in session or session['role'] != 'admin':
            return jsonify({'error': 'Admin access required'}), 403
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def home():
    return '''
    <h1>Vulnerable Test Application</h1>
    <p>This application contains intentional vulnerabilities for security testing.</p>
    <ul>
        <li><a href="/login">Login</a></li>
        <li><a href="/register">Register</a></li>
        <li><a href="/products">Products</a></li>
        <li><a href="/search">Search</a></li>
        <li><a href="/admin">Admin Panel</a></li>
    </ul>
    <p><strong>WARNING:</strong> Do not use in production!</p>
    '''

# VULNERABILITY: SQL Injection in login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # VULNERABLE: Direct string concatenation in SQL query
        conn = get_db()
        cursor = conn.cursor()
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        
        try:
            cursor.execute(query)
            user = cursor.fetchone()
            
            if user:
                session['username'] = user[1]
                session['role'] = user[3]
                return redirect('/dashboard')
            else:
                return render_template_string('''
                    <h2>Login Failed</h2>
                    <p>Invalid credentials for user: {{ username }}</p>
                    <a href="/login">Try again</a>
                ''', username=username)  # VULNERABILITY: Reflected XSS
                
        except Exception as e:
            # VULNERABILITY: Information disclosure in error messages
            return f"Database error: {str(e)}"
        finally:
            conn.close()
    
    return '''
    <h2>Login</h2>
    <form method="post">
        Username: <input type="text" name="username" required><br><br>
        Password: <input type="password" name="password" required><br><br>
        <input type="submit" value="Login">
    </form>
    <p><a href="/register">Register new account</a></p>
    '''

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']  # VULNERABILITY: No password strength validation
        email = request.form['email']
        
        conn = get_db()
        cursor = conn.cursor()
        
        try:
            cursor.execute("INSERT INTO users (username, password, email) VALUES (?, ?, ?)",
                          (username, password, email))  # VULNERABILITY: Plain text password storage
            conn.commit()
            return "Registration successful! <a href='/login'>Login</a>"
        except sqlite3.IntegrityError:
            return "Username already exists"
        finally:
            conn.close()
    
    return '''
    <h2>Register</h2>
    <form method="post">
        Username: <input type="text" name="username" required><br><br>
        Password: <input type="password" name="password" required><br><br>
        Email: <input type="email" name="email" required><br><br>
        <input type="submit" value="Register">
    </form>
    '''

@app.route('/dashboard')
@require_login
def dashboard():
    return f'''
    <h2>Welcome {session['username']}!</h2>
    <p>Role: {session['role']}</p>
    <ul>
        <li><a href="/products">View Products</a></li>
        <li><a href="/profile/{session['username']}">My Profile</a></li>
        <li><a href="/admin">Admin Panel</a> (if admin)</li>
        <li><a href="/logout">Logout</a></li>
    </ul>
    '''

# VULNERABILITY: Insecure Direct Object Reference (IDOR)
@app.route('/profile/<username>')
@require_login
def profile(username):
    # VULNERABILITY: No authorization check - users can view other profiles
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT username, email, role FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    
    if user:
        return f'''
        <h2>Profile: {user[0]}</h2>
        <p>Email: {user[1]}</p>
        <p>Role: {user[2]}</p>
        <a href="/dashboard">Back to Dashboard</a>
        '''
    else:
        return "User not found"

# VULNERABILITY: SQL Injection in search
@app.route('/search')
def search():
    category = request.args.get('category', '')
    
    if category:
        conn = get_db()
        cursor = conn.cursor()
        
        # VULNERABLE: String concatenation in SQL query
        query = f"SELECT * FROM products WHERE category = '{category}'"
        
        try:
            cursor.execute(query)
            products = cursor.fetchall()
            
            results = "<h2>Search Results</h2>"
            for product in products:
                results += f"<p>{product[1]} - ${product[2]}</p>"
            
            return results + '<br><a href="/search">New Search</a>'
            
        except Exception as e:
            # VULNERABILITY: Error information disclosure
            return f"Search error: {str(e)}"
        finally:
            conn.close()
    
    return '''
    <h2>Product Search</h2>
    <form>
        Category: <input type="text" name="category" placeholder="electronics, books, etc.">
        <input type="submit" value="Search">
    </form>
    <p>Try searching for: electronics, books</p>
    '''

@app.route('/products')
def products():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    conn.close()
    
    html = "<h2>Products</h2>"
    for product in products:
        html += f'''
        <div>
            <h3>{product[1]}</h3>
            <p>Price: ${product[2]}</p>
            <p>{product[3]}</p>
            <a href="/product/{product[0]}">View Details</a>
        </div><br>
        '''
    
    return html

# VULNERABILITY: Stored XSS in comments
@app.route('/product/<int:product_id>', methods=['GET', 'POST'])
def product_detail(product_id):
    if request.method == 'POST' and 'username' in session:
        comment = request.form['comment']
        
        conn = get_db()
        cursor = conn.cursor()
        # VULNERABILITY: No input sanitization for XSS
        cursor.execute("INSERT INTO comments (product_id, username, comment) VALUES (?, ?, ?)",
                      (product_id, session['username'], comment))
        conn.commit()
        conn.close()
    
    # Get product and comments
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
    product = cursor.fetchone()
    
    cursor.execute("SELECT username, comment FROM comments WHERE product_id = ?", (product_id,))
    comments = cursor.fetchall()
    conn.close()
    
    if not product:
        return "Product not found"
    
    html = f'''
    <h2>{product[1]}</h2>
    <p>Price: ${product[2]}</p>
    <p>{product[3]}</p>
    
    <h3>Comments</h3>
    '''
    
    for comment in comments:
        # VULNERABILITY: Direct output of user content (Stored XSS)
        html += f"<p><strong>{comment[0]}:</strong> {comment[1]}</p>"
    
    if 'username' in session:
        html += '''
        <form method="post">
            <textarea name="comment" placeholder="Add your comment..." required></textarea><br>
            <input type="submit" value="Add Comment">
        </form>
        '''
    
    return html

# VULNERABILITY: Missing authorization check
@app.route('/admin')
def admin():
    # VULNERABILITY: Only checks if user is logged in, not if they're admin
    if 'username' not in session:
        return redirect('/login')
    
    # VULNERABILITY: Client-side role check only
    if session.get('role') == 'admin':
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()
        conn.close()
        
        html = "<h2>Admin Panel</h2><h3>All Users:</h3>"
        for user in users:
            html += f"<p>ID: {user[0]}, Username: {user[1]}, Role: {user[3]}, Email: {user[4]}</p>"
        
        return html
    else:
        return "Access denied"

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

# API endpoints for additional testing
@app.route('/api/users/<int:user_id>')
@require_login
def api_get_user(user_id):
    # VULNERABILITY: IDOR - no authorization check
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, email, role FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()
    
    if user:
        return jsonify({
            'id': user[0],
            'username': user[1],
            'email': user[2],
            'role': user[3]
        })
    else:
        return jsonify({'error': 'User not found'}), 404

@app.route('/api/admin/users')
@require_admin
def api_admin_users():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, email, role FROM users")
    users = cursor.fetchall()
    conn.close()
    
    return jsonify([{
        'id': user[0],
        'username': user[1],
        'email': user[2],
        'role': user[3]
    } for user in users])

if __name__ == '__main__':
    init_db()
    print("🚨 Starting Vulnerable Web Application")
    print("⚠️  WARNING: This application contains intentional vulnerabilities!")
    print("🔗 Access the application at: http://localhost:8081")
    print()
    print("📋 Available test endpoints:")
    print("   - /login (SQL Injection testing)")
    print("   - /search (SQL Injection & XSS testing)")
    print("   - /profile/<username> (IDOR testing)")
    print("   - /product/<id> (Stored XSS testing)")
    print("   - /admin (Access control testing)")
    print("   - /api/users/<id> (API security testing)")
    
    # VULNERABILITY: Debug mode enabled and weak host binding
    app.run(debug=True, host='0.0.0.0', port=8081)
