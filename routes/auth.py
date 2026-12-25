from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash
)

from flask_login import login_user, logout_user

from models import db, User

auth = Blueprint('auth', __name__)


# Registration
@auth.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')

        if not username or not email or not password:
            flash('Please fill in all required fields.', 'error')
            return redirect(url_for('auth.register'))

        if len(username) > 100 or len(email) > 120:
            flash('The entered information is too long.', 'error')
            return redirect(url_for('auth.register'))

        if '@' not in email or '.' not in email.split('@')[-1]:
            flash('Please enter a valid email address.', 'error')
            return redirect(url_for('auth.register'))

        if len(password) < 8:
            flash('Password must contain at least 8 characters.', 'error')
            return redirect(url_for('auth.register'))

        if password != confirm_password:
            flash('Passwords do not match.', 'error')
            return redirect(url_for('auth.register'))

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash('An account with this email already exists.', 'error')
            return redirect(url_for('auth.register'))

        new_user = User(
            username=username,
            email=email
        )

        new_user.set_password(password)

        db.session.add(new_user)
        db.session.commit()

        login_user(new_user)

        flash('Welcome to PrepOra! Your account is ready.', 'success')

        return redirect(url_for('dashboard'))

    return render_template('register.html')


# Login
@auth.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):

            login_user(user)

            flash('Welcome back!', 'success')

            return redirect(url_for('dashboard'))

        flash('Incorrect email or password.', 'error')

    return render_template('login.html')


# Logout
@auth.route('/logout')
def logout():

    logout_user()

    flash('You have been logged out.', 'success')

    return redirect(url_for('auth.login'))