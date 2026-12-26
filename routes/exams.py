
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from datetime import datetime, date

from models import db, Exam

exams = Blueprint('exams', __name__)


# Display exams
@exams.route('/exams')
@login_required
def exam_list():

    user_exams = Exam.query.filter_by(
        user_id=current_user.id
    ).order_by(Exam.exam_date).all()

    today = date.today()

    for exam in user_exams:
        exam.days_left = (exam.exam_date - today).days

    return render_template(
        'exams.html',
        exams=user_exams
    )


# Add a new exam
@exams.route('/exams/add', methods=['POST'])
@login_required
def add_exam():

    exam_name = request.form.get('exam_name')
    subject = request.form.get('subject')
    exam_date = request.form.get('exam_date')
    exam_time = request.form.get('exam_time')
    priority = request.form.get('priority')

    if not exam_name or not subject or not exam_date:
        flash('Please fill in all required fields.', 'danger')
        return redirect(url_for('exams.exam_list'))

    try:
        new_exam = Exam(
            exam_name=exam_name,
            subject=subject,
            exam_date=datetime.strptime(
                exam_date, '%Y-%m-%d'
            ).date(),
            exam_time=datetime.strptime(
                exam_time, '%H:%M'
            ).time() if exam_time else None,
            priority=priority or 'Medium',
            user_id=current_user.id
        )

        db.session.add(new_exam)
        db.session.commit()

        flash('Exam added successfully!', 'success')

    except ValueError:
        flash('Please enter a valid exam date or time.', 'danger')

    return redirect(url_for('exams.exam_list'))


# Edit an existing exam
@exams.route('/exams/edit/<int:exam_id>', methods=['GET', 'POST'])
@login_required
def edit_exam(exam_id):

    exam = Exam.query.filter_by(
        id=exam_id,
        user_id=current_user.id
    ).first_or_404()

    if request.method == 'POST':

        exam_name = request.form.get('exam_name')
        subject = request.form.get('subject')
        exam_date = request.form.get('exam_date')
        exam_time = request.form.get('exam_time')
        priority = request.form.get('priority')

        if not exam_name or not subject or not exam_date:
            flash('Please fill in all required fields.', 'danger')
            return redirect(
                url_for('exams.edit_exam', exam_id=exam.id)
            )

        try:
            exam.exam_name = exam_name
            exam.subject = subject
            exam.exam_date = datetime.strptime(
                exam_date, '%Y-%m-%d'
            ).date()

            exam.exam_time = (
                datetime.strptime(exam_time, '%H:%M').time()
                if exam_time else None
            )

            exam.priority = priority or 'Medium'

            db.session.commit()

            flash('Exam updated successfully!', 'success')
            return redirect(url_for('exams.exam_list'))

        except ValueError:
            flash('Please enter a valid exam date or time.', 'danger')

    return render_template(
        'edit_exam.html',
        exam=exam
    )


# Delete an existing exam
@exams.route('/exams/delete/<int:exam_id>', methods=['POST'])
@login_required
def delete_exam(exam_id):

    exam = Exam.query.filter_by(
        id=exam_id,
        user_id=current_user.id
    ).first_or_404()

    db.session.delete(exam)
    db.session.commit()

    flash('Exam deleted successfully!', 'success')

    return redirect(url_for('exams.exam_list'))
