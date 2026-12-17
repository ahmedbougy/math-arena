from . import auth_bp
from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from sqlalchemy.exc import IntegrityError
from ...models import User, UserProgress, Question
from ... import models
from ...extensions import db

@auth_bp.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username','').strip()
        password = request.form.get('password','')
        study_year = request.form.get('study_year','')
        if not username:
            flash('Username is required.', 'danger')
            return redirect(url_for('auth.register'))
        if not password:
            flash('Password is required.', 'danger')
            return redirect(url_for('auth.register'))
        elif len(password) < 6:
            flash('Password must be at least 6 characters.', 'danger')
            return redirect(url_for('auth.register'))

        if not study_year or study_year not in ('1AS', '2AS', '3AS'):
            flash('Study year must be 1AS, 2AS, or 3AS', 'danger')
            return redirect(url_for('auth.register'))
        
        new_user = User(username=username, study_year= study_year)
        new_user.set_password(password)

        try :
            db.session.add(new_user)
            db.session.commit()

            flash('Account created successfully! You can now log in.', 'success')# ستظهر فور وصوله لصفحة login
            return redirect(url_for('auth.login'))
        
        except IntegrityError:
            db.session.rollback()
            flash(f"Error: Username '{username}' already exists!", 'danger')

            return redirect(url_for('auth.register'))

    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('main.dashboard'))
        else :
            flash('Invalid username or password!', 'danger')

    return render_template('login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.home'))