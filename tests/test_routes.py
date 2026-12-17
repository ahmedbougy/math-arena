from app.models import User, Question

def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200

def test_register(client):
    response = client.post('/register', data={
        'username': 'testuser',
        'password': 'testpass123',
        'study_year': '2AS'
    })
    assert response.status_code in (200, 302)

def test_failed_register(client):
    response = client.post('/register', data={
                'username': '', # Empty username
                'password': 'testpass123',
                'study_year': '2AS'}, follow_redirects=True)
    assert b'Username is required' in response.data

    response = client.post('/register', data={
                'username': 'testuser',
                'password': '', # Empty password
                'study_year': '2AS'}, follow_redirects=True)
    assert b'Password is required' in response.data

    response = client.post('/register', data={
                'username': 'testuser',
                'password': 'test', # Short password
                'study_year': '2AS'}, follow_redirects=True)
    assert b'Password must be at least 6 characters' in response.data

    #test_register_whitespace_username
    response = client.post('/register', data={
        'username': ' ',
        'password': 'testpass123',
        'study_year': '2AS'
    }, follow_redirects=True)
    assert b'Username is required' in response.data

    #with_missing_fields
    response = client.post('/register', data={
        'study_year': '2AS'
    }, follow_redirects=True)
    assert b'Username is required' in response.data

    #test_register_whit_required_study_year
    response = client.post('/register', data={
        'username': 'testuser',
        'password': 'testpass123',
        'study_year': '99'
    }, follow_redirects=True)
    assert b'Study year must be 1AS, 2AS, or 3AS' in response.data

    #test_register_with_the_same_username
    response = client.post('/register', data={
            'username': 'testuser',
            'password': 'testpass123',
            'study_year': '2AS'
        })
    assert response.status_code in (200, 302)

    response_2 = client.post('/register', data={
        'username': 'testuser',
        'password': 'testpass123',
        'study_year': '2AS'
    }, follow_redirects=True)
    assert response_2.status_code in (200, 302)

    assert b"already exists" in response_2.data

def test_login(client):
    response = client.post('/register', data={
                'username': 'testuser',
                'password': 'testpass123',
                'study_year': '2AS'
            })
    assert response.status_code in (200, 302)

    response_2 = client.post('/login', data={
        'username': 'testuser',
        'password': 'testpass123',
    }, follow_redirects=True)
    assert response_2.status_code == 200
    assert b"Welcome back" in response_2.data

def test_wrong_username_login(client):
    response = client.post('/register', data={
                'username': 'testuser',
                'password': 'testpass123',
                'study_year': '2AS'
            })
    assert response.status_code in (200, 302)

    response_2 = client.post('/login', data={
        'username': 'wrong_username',
        'password': 'testpass123',
    })
    assert response_2.status_code == 200
    assert b'Invalid username or password' in response_2.data

def test_wrong_password_login(client):
    response = client.post('/register', data={
                'username': 'testuser',
                'password': 'testpass123',
                'study_year': '2AS'
            })
    assert response.status_code in (200, 302)

    response_2 = client.post('/login', data={
        'username': 'testuser',
        'password': 'wrong_password',
    })
    assert response_2.status_code == 200
    assert b'Invalid username or password' in response_2.data

def test_leaderboard_order(app, users, question):
    users.post('/play', data={'answer': '4'})
    response = users.get('/see_the_best')
    assert response.status_code == 200
    # تحقق أن testuser2 يظهر قبل testuser1
    data = response.data.decode('utf-8')
    # الذي يظهر أولا في صفحة يحمل رقم اندكس أصغر
    pos_user2 = data.find('testuser2')
    pos_user1 = data.find('testuser1')
    assert pos_user2 != -1 and pos_user1 != -1
    assert pos_user2 < pos_user1  # testuser2 يظهر أولاً

def test_logout_page(logged_in_client):
    logged_in_client.get('/logout', follow_redirects=True)
    response = logged_in_client.get('/dashboard', follow_redirects=True)
    assert b"Welcome back" not in response.data
    assert b"Login" in response.data
    