from peewee import Model, CharField
from .db import db

class Book(Model):
    title = CharField()
    genre = CharField()

    class Meta:
        database = db