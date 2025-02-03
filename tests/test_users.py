import json

def create_test_user(client, username='testuser',
                     email='test@test.com', password='TestPass123'):
    return client.post('/users',
        data=json.dumps({
            'username': username,
            'email': email,
            'password': password
        }),
        content_type='application/json'
    )

def test_get_users_empty(client):
    response = client.get('/users')
    assert response.status_code == 200
    assert response.json == []

def test_create_user_success(client):
    response = create_test_user(client)
    assert response.status_code == 201
    assert response.json['username'] == 'testuser'
    assert 'password_hash' not in response.json

def test_create_user_missing_fields(client):
    response = client.post('/users',
        data=json.dumps({'username': 'only_username'}),
        content_type='application/json'
    )
    assert response.status_code == 400

def test_create_duplicate_user(client):
    create_test_user(client)
    response = create_test_user(client)
    assert response.status_code == 409

def test_get_user_by_id(client):
    create_test_user(client)
    response = client.get('/users/1')
    assert response.status_code == 200
    assert response.json['id'] == 1

def test_get_user_not_found(client):
    response = client.get('/users/999')
    assert response.status_code == 404

def test_delete_user(client):
    create_test_user(client)
    response = client.delete('/users/1')
    assert response.status_code == 200
    user = client.get('/users/1')
    assert user.json['is_active'] == False
