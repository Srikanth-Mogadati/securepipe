from flask import Blueprint, request, jsonify
from app.models.user import User, bcrypt
from app.database.db import db

users_bp = Blueprint('users', __name__)

@users_bp.route('/users', methods=['GET'])
def get_users():
    users = User.query.filter_by(is_active=True).all()
    return jsonify([u.to_dict() for u in users]), 200

@users_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data or not all(k in data for k in
                          ('username', 'email', 'password')):
        return jsonify({'error': 'Missing required fields'}), 400

    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': 'Username already exists'}), 409

    user = User(
        username=data['username'],
        email=data['email']
    )
    user.set_password(data['password'])
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201

@users_bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict()), 200

@users_bp.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    user.is_active = False
    db.session.commit()
    return jsonify({'message': 'User deactivated'}), 200

@users_bp.route('/users/search', methods=['GET'])
def search_user():
    username = request.args.get('username', '')
    from app.database.db import db
    # Bandit B608: SQL injection risk
    query = "SELECT * FROM user WHERE username = '" + username + "'"
    result = db.session.execute(query)
    return jsonify([dict(r) for r in result]), 200
