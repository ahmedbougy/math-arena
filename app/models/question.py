from ..extensions import db


class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    level = db.Column(db.Integer, nullable=False)
    study_year = db.Column(db.String(10), nullable=False)
    text = db.Column(db.Text, nullable=False)
    option1 = db.Column(db.String(200), nullable=False)      # الخيار الأول
    option2 = db.Column(db.String(200), nullable=False)      # الخيار الثاني
    option3 = db.Column(db.String(200), nullable=False)
    answer = db.Column(db.Text, nullable=False)

    progress = db.relationship('UserProgress', backref='question')

    def __repr__(self):
        return f'Question {self.text}'