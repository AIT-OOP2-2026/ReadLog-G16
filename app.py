from flask import Flask, render_template
from models import initialize_database, Book, User, Log
from routes import blueprints
from peewee import fn
from routes.genre_ranking import genre_ranking_bp
from total_ranking import total_ranking_bp
from age_ranking import get_age_ranking

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)

app.register_blueprint(genre_ranking_bp)
app.register_blueprint(total_ranking_bp)

# ジャンル別ランキングのデータを取得する関数

def get_genre_ranking():
    rankings = (
        Book
        .select(Book.genre, fn.COUNT(Book.id).alias('count'))
        .group_by(Book.genre)
        .order_by(fn.COUNT(Book.id).desc())
    )
    labels = [item.genre for item in rankings]
    counts = [item.count for item in rankings]
    return labels, counts

# ホームページのルート
@app.route('/')
def index():
    labels, counts = get_genre_ranking()

    return render_template(
        'index.html',
        labels=labels,
        counts=counts,
        user_count=User.select().count(),
        book_count=Book.select().count(),
        log_count=Log.select().count()
    )

@app.route('/age_ranking')
def age_ranking():
    ranking = get_age_ranking()
    return render_template('age_ranking.html', age_ranking=ranking)
    
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)