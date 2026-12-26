
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

login_manager = LoginManager()

login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'


# User database model
class User(UserMixin, db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(120), unique=True, nullable=False)

    password_hash = db.Column(db.String(256), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


# Load logged-in user
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# Exam database model
class Exam(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    exam_name = db.Column(db.String(150), nullable=False)

    subject = db.Column(db.String(100), nullable=False)

    exam_date = db.Column(db.Date, nullable=False)

    exam_time = db.Column(db.Time, nullable=True)

    priority = db.Column(db.String(20), default="Medium")

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('user.id'),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )
