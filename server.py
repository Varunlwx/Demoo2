#!/usr/bin/env python3
"""
ZEECLOTHS Website Server with Login System
A Flask-based server with authentication and session management
Run with: python server.py
Then visit: http://YOUR_IP_ADDRESS:5000
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash
from functools import wraps
import os
import socket
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = 'zecloths_secret_key_2024'  # Change this in production

# Configuration
PORT = 5000
HOST = '0.0.0.0'  # Listen on all available network interfaces

# Simple user database (in production, use a real database)
USERS = {
    'admin': {
        'password': 'admin123',
        'name': 'Administrator',
        'email': 'admin@zecloths.com'
    },
    'user': {
        'password': 'user123',
        'name': 'Demo User',
        'email': 'user@zecloths.com'
    }
}

def login_required(f):
    """Decorator to check if user is logged in"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def get_local_ip():
    """Get the local IP address of the machine"""
    try:
        # Connect to a remote address to get local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

@app.route('/')
@login_required
def index():
    """Main page - requires login"""
    user_info = USERS.get(session.get('user_id'), {})
    return render_template('index.html', user=user_info)

@app.route('/about')
@login_required
def about():
    """About page - requires login"""
    user_info = USERS.get(session.get('user_id'), {})
    return render_template('about.html', user=user_info)

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page and authentication"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username in USERS and USERS[username]['password'] == password:
            session['user_id'] = username
            session['login_time'] = datetime.now().isoformat()
            flash('Login successful! Welcome to ZEECLOTHS.', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password. Please try again.', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout user and clear session"""
    session.clear()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Registration page (for demo purposes)"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        email = request.form.get('email')
        name = request.form.get('name')
        
        if username in USERS:
            flash('Username already exists. Please choose another.', 'error')
        elif len(password) < 6:
            flash('Password must be at least 6 characters long.', 'error')
        else:
            USERS[username] = {
                'password': password,
                'name': name,
                'email': email
            }
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/static/<path:filename>')
def static_files(filename):
    """Serve static files"""
    return app.send_static_file(filename)

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

def main():
    """Main function to start the server"""
    local_ip = get_local_ip()
    
    print("🚀 ZEECLOTHS Server Starting...")
    print("=" * 50)
    print(f"📁 Base directory: {os.path.dirname(os.path.abspath(__file__))}")
    print(f"🌐 Local access: http://localhost:{PORT}")
    print(f"🌐 Network access: http://{local_ip}:{PORT}")
    print(f"🔐 Login required to access main page")
    print(f"👤 Demo credentials:")
    print(f"   Username: admin, Password: admin123")
    print(f"   Username: user, Password: user123")
    print(f"⏹️  Press Ctrl+C to stop the server")
    print("=" * 50)
    
    try:
        app.run(host=HOST, port=PORT, debug=False)
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")

if __name__ == "__main__":
    main()
