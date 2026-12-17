from flask import Blueprint, render_template, request, redirect, url_for
from models import Book

# Blueprintの作成
book_bp = Blueprint('book', __name__, url_prefix='/books')


@book_bp.route('/')
def list():
    books = Book.select()
    return render_template('book_list.html', title='本一覧', items=books)


@book_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form['title']
        genre = request.form['genre']
        Book.create(title=title, genre=genre)
        return redirect(url_for('book.list'))

    return render_template('book_add.html')


@book_bp.route('/edit/<int:book_id>', methods=['GET', 'POST'])
def edit(book_id):
    book = Book.get_or_none(Book.id == book_id)
    if not book:
        return redirect(url_for('book.list'))

    if request.method == 'POST':
        book.title = request.form['title']
        book.genre = request.form['genre']
        book.save()
        return redirect(url_for('book.list'))

    return render_template('book_edit.html', book=book)