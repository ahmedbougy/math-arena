from . import main_bp
from flask import render_template
from flask_login import login_required
from ...extensions import db

@main_bp.route('/')
def home():
    return render_template('index.html')


@main_bp.route('/dashboard')
@login_required
def dashboard():
    return render_template ('dashboard.html')

@main_bp.route('/info')
@login_required
def info():
    return render_template('info.html')
