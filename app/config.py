import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'fallback-key')
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL', 'sqlite:///securepipe.db'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_EXPIRY_HOURS = 1
