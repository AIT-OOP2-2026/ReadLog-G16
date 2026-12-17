from .db import db
from .user import User
from .book import Book
from .log import Log

MODELS = [
    User,
    Book,
    Log,
]

# データベースの初期化関数
def initialize_database():
    db.connect()
    db.create_tables(MODELS, safe=True)
    db.close()