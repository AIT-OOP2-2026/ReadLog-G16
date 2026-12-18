from flask import Blueprint, request
from peewee import fn
from models import Log, Book

# 総合ランキング用のBlueprint
total_ranking_bp = Blueprint('total_ranking', __name__)


# app.pyを変えずに、トップページへランキングのデータを渡す
@total_ranking_bp.app_context_processor
def total_ranking():
    # トップページ以外では集計しない
    if request.endpoint != 'index':
        return {}

    # 読書記録をタイトルごとに数えて上位3件（同数ならタイトル順）
    rows = (
        Log.select(Book.title, fn.COUNT(Log.id).alias('count'))
        .join(Book)
        .group_by(Book.title)
        .order_by(fn.COUNT(Log.id).desc(), Book.title)
        .limit(3)
        .dicts()
    )
    return {
        'rank_labels': [f"{i}位 {row['title']}" for i, row in enumerate(rows, 1)],
        'rank_counts': [row['count'] for row in rows],
    }