from app.models import User
def test_play_no_questions_page(logged_in_client):
    response = logged_in_client.get('/play', follow_redirects=True)
    assert b"No questions available for this level" in response.data

def test_play_page(logged_in_client, question):
    response = logged_in_client.get('/play')
    assert response.status_code == 200
    assert b"What is 2+2?" in response.data

def test_correct_answer(logged_in_client, question, app):
    # 1. أرسل الإجابة الصحيحة
    logged_in_client.post('/play', data={'answer': '4'})
    
    # 2. تحقق من قاعدة البيانات
    with app.app_context():
        user = User.query.filter_by(username='testuser').first()
        assert user.score == 5  # 5 * level (1)

def test_wrong_answer(logged_in_client, question, app):
    # 1. أرسل الإجابة الصحيحة
    logged_in_client.post('/play', data={'answer': '5'})
    
    # 2. تحقق من قاعدة البيانات
    with app.app_context():
        user = User.query.filter_by(username='testuser').first()
        assert user.score == 0  # 5 * level (1)

