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
    users = User.select()
    books = Book.select()
    if request.method == 'POST':
        user_name = request.form.get('user_name', '').strip()
        book_title = request.form.get('book_title', '').strip()
        user = User.select().where(User.name == user_name).first()
        book = Book.select().where(Book.title == book_title).first()
        if not user or not book:
            return render_template(
                'log_add.html',
                users=users,
                books=books,
                error='読者または本が登録されていません。先に登録してください。',
                user_name=user_name,
                book_title=book_title
            )
        log_date = datetime.now()
        Log.create(user=user, book=book, log_date=log_date)
        return redirect(url_for('log.list'))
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