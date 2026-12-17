import pytest
from app import create_app
from app.extensions import db
from app.models import Question
from config import TestingConfig

import tempfile, os

@pytest.fixture
def app():

    app = create_app(TestingConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def logged_in_client(client):
    client.post('/register', data={
        'username': 'testuser',
        'password': 'testpass123',
        'study_year': '2AS'
    })
    client.post('/login', data={
        'username': 'testuser',
        'password': 'testpass123',
    })
    return client

@pytest.fixture
def question(app):
    with app.app_context():
        q = Question(
            level=1,
            study_year='2AS',
            text='What is 2+2?',
            option1='3',
            option2='4',
            option3='5',
            answer='4'
        )
        db.session.add(q)
        db.session.commit()
        return q
    
@pytest.fixture
def users(client):
    for i in range(1,3):
        client.post('/register', data={
                'username': f'testuser{i}',
                'password': 'testpass123',
                'study_year': '2AS'
            })
        client.post('/login', data={
                'username': f'testuser{i}',
                'password': 'testpass123',
            })

    return client