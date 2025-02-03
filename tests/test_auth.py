import json

def test_login_success(client):
    client.post('/users',
        data=json.dumps({
            'username': 'loginuser',
            'email': 'login@test.com',
            'password': 'TestPass123'
        }),
        content_type='application/json'
    )
    response = client.post('/auth/login',
        data=json.dumps({
            'username': 'loginuser',
            'password': 'TestPass123'
        }),
        content_type='application/json'
    )
    assert response.status_code == 200
    assert 'token' in response.json

def test_login_wrong_password(client):
    client.post('/users',
        data=json.dumps({
            'username': 'loginuser',
            'email': 'login@test.com',
            'password': 'TestPass123'
        }),
        content_type='application/json'
    )
    response = client.post('/auth/login',
        data=json.dumps({
            'username': 'loginuser',
            'password': 'wrongpassword'
        }),
        content_type='application/json'
    )
    assert response.status_code == 401

def test_login_missing_fields(client):
    response = client.post('/auth/login',
        data=json.dumps({'username': 'only'}),
        content_type='application/json'
    )
    assert response.status_code == 400
