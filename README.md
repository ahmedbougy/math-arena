# 🧮 Math Arena

An interactive educational platform for high school students (1AS, 2AS, 3AS) — math questions, scoring system, levels, and a leaderboard.

## 🚀 Run Locally

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply database migrations
flask --app "app:create_app()" db upgrade

# 4. Seed the database with questions
flask --app "app:create_app()" seed-db

# 5. Run the app
python run.py
```

Then open: `http://localhost:5000`

## 🧪 Tests

```bash
pytest
```

## 🐳 Docker

```bash
docker build -t math-arena .
docker run -p 5000:5000 math-arena
```

## 🛠️ Tech Stack

- **Flask** — Web framework
- **Flask-SQLAlchemy** — ORM
- **Flask-Login** — Authentication
- **Flask-Migrate** — Database migrations
- **pytest** — Testing
- **Gunicorn** — Production server
- **Docker** — Containerization

## 📁 Project Structure

```
math-arena-en/
├── app/
│   ├── blueprints/     # Routes (auth, main, game, leaderboard)
│   ├── models/         # Database models
│   ├── templates/      # HTML templates
│   ├── extensions.py   # db, login_manager, migrate
│   └── __init__.py     # create_app()
├── migrations/         # Database migrations
├── tests/              # Test suite
├── config.py           # Configuration
├── run.py              # Entry point
└── requirements.txt    # Dependencies
```