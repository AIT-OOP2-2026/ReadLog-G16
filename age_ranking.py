from peewee import fn
from models import User, Book, Log

# 表示する年代(0は10歳未満、50は50代以上)
AGE_GROUPS = [0, 10, 20, 30, 40, 50]

# 年代別ランキングTOP3を集計
def get_age_ranking():
    # 50歳以上はすべて50にまとめる
    age_group = fn.MIN((User.age / 10) * 10, 50)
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
    ranking = {age: [] for age in AGE_GROUPS}
    for row in rows:
        books = ranking[row['age_group']]
        if len(books) < 3:
            books.append(row)
    return ranking