from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from backend.utils import check_password
from backend.app import db # App DB instance will be registered on main app, imported dynamically or defined globally

auth_bp = Blueprint('auth', __name__, template_folder='../templates')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    # If user is already logged in, redirect to dashboard
    if 'user_id' in session:
        return redirect(url_for('routes.dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Query matching username
        user = db.fetch_one("SELECT * FROM Users WHERE username = %s", (username,))
        
        if user and check_password(password, user['password_hash']):
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            db.insert_system_log("AUTH", "INFO", f"User '{username}' logged in successfully.")
            return redirect(url_for('routes.dashboard'))
        else:
            db.insert_system_log("AUTH", "WARNING", f"Failed login attempt for username '{username}'.")
            flash('Invalid username or password.', 'danger')
            
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    username = session.get('username', 'Unknown')
    session.clear()
    db.insert_system_log("AUTH", "INFO", f"User '{username}' logged out.")
    return redirect(url_for('auth.login'))
