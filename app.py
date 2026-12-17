from flask import Flask, render_template
from models import initialize_database, User, Book, Log
from routes import blueprints
from age_ranking import get_age_ranking

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)

# ホームページのルート
@app.route('/')
def index():
    return render_template(
        'index.html',
        user_count=User.select().count(),
        book_count=Book.select().count(),
        log_count=Log.select().count(),
    )

# 年代別ランキングのページ
@app.route('/age-ranking')
def age_ranking():
    return render_template('age_ranking.html', age_ranking=get_age_ranking())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)