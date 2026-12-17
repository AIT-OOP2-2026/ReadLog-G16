from flask import Blueprint, render_template
from peewee import fn
from models import Book

# Blueprintの作成
genre_ranking_bp = Blueprint(
    'genre_ranking',
    __name__,
    url_prefix='/genre_ranking'
)


# ジャンル別ランキング画面
@genre_ranking_bp.route('/')
def ranking():
    rankings = (
        Book
        .select(Book.genre, fn.COUNT(Book.id).alias('count'))
        .group_by(Book.genre)
        .order_by(fn.COUNT(Book.id).desc())
    )

    labels = [item.genre for item in rankings]
    counts = [item.count for item in rankings]

    return render_template(
        'genre_ranking.html',
        labels=labels,
        counts=counts
    )