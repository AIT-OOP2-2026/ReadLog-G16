from .user import user_bp
from .book import book_bp
from .log import log_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  book_bp,
  log_bp
]
