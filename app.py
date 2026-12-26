
import os

from datetime import date
from flask import Flask, render_template
from flask_login import login_required, current_user

from config import Config
from models import db, login_manager, User, Exam
from routes.auth import auth
from routes.exams import exams


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    # Initialize database
    db.init_app(app)

    # Initialize login manager
    login_manager.init_app(app)

    # Register blueprints
    app.register_blueprint(auth)
    app.register_blueprint(exams)

    # Home page
    @app.route('/')
    def home():
        return render_template('index.html')

    # Protected dashboard
    @app.route('/dashboard')
    @login_required
    def dashboard():

        # Get all exams belonging to the logged-in user
        all_exams = Exam.query.filter_by(
            user_id=current_user.id
        ).order_by(Exam.exam_date).all()

        # Get upcoming exams
        today = date.today()

        upcoming_exams = [
            exam for exam in all_exams
            if exam.exam_date >= today
        ]

        # Calculate days remaining
        for exam in upcoming_exams:
            exam.days_left = (exam.exam_date - today).days

        # Find nearest upcoming exam
        next_exam = upcoming_exams[0] if upcoming_exams else None

        # Count unique subjects
        subject_count = len(set(
            exam.subject for exam in all_exams
        ))

        return render_template(
            'dashboard.html',
            user=current_user,
            exams=upcoming_exams,
            next_exam=next_exam,
            upcoming_count=len(upcoming_exams),
            subject_count=subject_count
        )

    # Create database
    with app.app_context():

        os.makedirs(app.instance_path, exist_ok=True)

        db.create_all()

    # Print registered routes
    print("\nPREPORA REGISTERED ROUTES:")
    print(app.url_map)

    return app


app = create_app()


if __name__ == '__main__':
    app.run(debug=True)
