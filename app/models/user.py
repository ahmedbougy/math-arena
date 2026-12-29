from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin 
from ..extensions import db

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    study_year = db.Column(db.String(10), nullable=False)
    level = db.Column(db.Integer, default=1, nullable=False)
    score = db.Column(db.Integer, default=0, nullable=False)

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

    def __repr__(self):
        return f'<User {self.username}>'


class UserProgress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey('question.id'), nullable=False)
    user = db.relationship('User', backref='progress')
    #في المشاريع الحديثة مع SQLAlchemy يُفضَّل غالباً استخدام back_populates بدل backref

