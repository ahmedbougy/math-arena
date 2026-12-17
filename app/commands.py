import json
import os
import click
from flask.cli import with_appcontext
from .extensions import db
from .models import Question

@click.command('seed-db')
@with_appcontext
def seed_db():
    if Question.query.count() > 0:
        click.echo("Database already seeded. Skipping...")
        return
    
    questions_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "questions.json")
    with open(questions_path, 'r', encoding='utf-8') as f :
        questions = json.load(f)

    for item in questions :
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
    click.echo(f"Seeded {len(questions)} questions.")