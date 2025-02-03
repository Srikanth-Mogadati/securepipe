from flask import Flask
from app.config import Config
from app.database.db import init_db
from app.routes.users import users_bp
from app.routes.auth import auth_bp

def create_app(config=Config):
    app = Flask(__name__)
    app.config.from_object(config)

    init_db(app)

    app.register_blueprint(users_bp)
    app.register_blueprint(auth_bp)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=False, host='0.0.0.0', port=5000)
