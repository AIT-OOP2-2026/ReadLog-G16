from peewee import Model, ForeignKeyField, DateTimeField
from .db import db
from .user import User
from .book import Book

class Log(Model):
    user = ForeignKeyField(User, backref='logs')
    book = ForeignKeyField(Book, backref='logs')
    log_date = DateTimeField()

    class Meta:
        database = db