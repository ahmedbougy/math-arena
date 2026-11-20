from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.exc import IntegrityError
import os
from dotenv import load_dotenv
import json

app = Flask(__name__)
load_dotenv()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', f"sqlite:///{os.path.join(BASE_DIR, 'math_arena.db')}")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-fallback-key')

if app.config['SQLALCHEMY_DATABASE_URI'].startswith("postgres://"):
    app.config['SQLALCHEMY_DATABASE_URI'] = app.config['SQLALCHEMY_DATABASE_URI'].replace("postgres://", "postgresql+psycopg://", 1)

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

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

class UserProgress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey('question.id'), nullable=False)
    user = db.relationship('User', backref='progress')

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(user_id)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        study_year = request.form.get('study_year')

        new_user = User(username=username, study_year= study_year)
        new_user.set_password(password)

        try :
            db.session.add(new_user)
            db.session.commit()

            flash('Account created successfully! You can now log in.', 'success')# ستظهر فور وصوله لصفحة login
            return redirect(url_for('login'))
        
        except IntegrityError:
            db.session.rollback()
            flash(f"Error: Username '{username}' already exists!", 'danger')

            return redirect(url_for('register'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else :
            flash('Invalid username or password!', 'danger')

    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template ('dashboard.html')

@app.route('/see_the_best')
@login_required
def see_the_best():
    top_ten = User.query.order_by(
        User.score.desc(),
        User.id.asc()
    ).limit(10).all()

    return render_template("see_the_best.html", top_ten=top_ten)


@app.route('/info')
@login_required
def info():
    return render_template('info.html')

@app.route('/play', methods=['GET', 'POST'])
@login_required
def play():
    level = current_user.level
    study_year = current_user.study_year

    all_question = Question.query.filter_by(
        level=level,
        study_year=study_year
    ).all()

    if not all_question:
        # إذا لم توجد أسئلة لهذا المستوى، ربما وصلنا لنهاية اللعبة
        flash('No questions available for this level. You have completed the game!', 'info')
        return redirect(url_for('dashboard'))

    solved_ids = [p.question_id for p in current_user.progress]
    unsolved_questions  = [q for q in all_question if q.id not in solved_ids]

    if not unsolved_questions :
        current_user.level += 1
        flash('Congratulations! You finished this level. Welcome to the next level!', 'success')
        db.session.commit()
        return redirect(url_for('dashboard'))

    question = unsolved_questions[0]
    if request.method == 'POST':
        answer = request.form.get('answer')
        if answer == question.answer :
            current_user.score += (5 * current_user.level)
            new_progress = UserProgress(user_id=current_user.id, question_id=question.id)
            db.session.add(new_progress)
            db.session.commit()
            flash('Great! Correct answer.', 'success')
        else :
            flash('Wrong! Focus more.', 'danger')

        return redirect(url_for('play'))

    import random
    options = [question.option1, question.option2, question.option3]
    random.shuffle(options)

    return render_template('play.html', question=question, options=options)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))


def seed_database():
# التحقق من وجود أسئلة مسبقاً لتجنب التكرار
    if Question.query.count() > 0:
        print("Database already seeded. Skipping...")
        return

    print("Seeding database...")
    try:
        with open('questions.json', 'r', encoding='utf-8') as f:
            questions_data = json.load(f)
            
        for item in questions_data:
            new_q = Question(
                level=item['level'],
                study_year=item['study_year'],
                text=item['text'],
                option1=item['option1'],
                option2=item['option2'],
                option3=item['option3'],
                answer=item['answer']
            )
            db.session.add(new_q)
        
        db.session.commit()
        print(f"✅ Successfully seeded {len(questions_data)} questions!")
    except FileNotFoundError:
        print("❌ questions.json not found. Skipping seeding.")
    except Exception as e:
        print(f"❌ Error seeding database: {e}")

# استدعاء الدالة عند بدء التشغيل
with app.app_context():
    db.create_all()
    seed_database()

if __name__ == '__main__':
    app.run(debug=True)