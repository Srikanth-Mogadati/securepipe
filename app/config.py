import os

class Config:
    SECRET_KEY = 'super-secret-hardcoded-key-123'  # Bandit B105
    SQLALCHEMY_DATABASE_URI = 'sqlite:///securepipe.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_EXPIRY_HOURS = 1
