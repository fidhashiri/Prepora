import os

from flask import Flask, render_template

from config import Config
from models import db, login_manager


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    # Initialize database
    db.init_app(app)

    # Initialize login manager
    login_manager.init_app(app)

    # Home route
    @app.route('/')
    def home():
        return render_template('index.html')

    # Create database tables
    with app.app_context():
        os.makedirs(app.instance_path, exist_ok=True)
        db.create_all()

    return app


app = create_app()


if __name__ == '__main__':
    app.run(debug=True)