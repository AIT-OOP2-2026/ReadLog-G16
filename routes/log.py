from flask import Blueprint, render_template, request, redirect, url_for
from models import Log, User, Book
from datetime import datetime

# Blueprintの作成
log_bp = Blueprint('log', __name__, url_prefix='/logs')


@log_bp.route('/')
def list():
    logs = (
        Log.select(Log, User, Book)
        .join(User)
        .switch(Log)
        .join(Book)
        .order_by(Log.id)
    )
    return render_template('log_list.html', title='読書記録一覧', items=logs)


@log_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        user_id = request.form['user_id']
        book_id = request.form['book_id']
        log_date = datetime.now()
        Log.create(user=user_id, book=book_id, log_date=log_date)
        return redirect(url_for('log.list'))

    users = User.select()
    books = Book.select()
    return render_template('log_add.html', users=users, books=books)


@log_bp.route('/edit/<int:log_id>', methods=['GET', 'POST'])
def edit(log_id):
    log = Log.get_or_none(Log.id == log_id)
    if not log:
        return redirect(url_for('log.list'))

    if request.method == 'POST':
        log.user = request.form['user_id']
        log.book = request.form['book_id']
        log.save()
        return redirect(url_for('log.list'))

    users = User.select()
    books = Book.select()
    return render_template('log_edit.html', log=log, users=users, books=books)