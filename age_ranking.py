from peewee import fn
from models import User, Book, Log

# 年代別ランキングTOP3を集計
def get_age_ranking():
    age_group = (User.age / 10) * 10
    count = fn.COUNT(Log.id)

    rows = (
        Log.select(
            age_group.alias('age_group'),
            Book.title.alias('title'),
            count.alias('read_count')
        )
        .join(User)
        .switch(Log)
        .join(Book)
        .group_by(age_group, Book.id)
        .order_by(age_group, count.desc(), Book.id)
        .dicts()
    )

    # 年代ごとに上位3件だけを残す
    ranking = {}
    for row in rows:
        books = ranking.setdefault(row['age_group'], [])
        if len(books) < 3:
            books.append(row)
    return ranking