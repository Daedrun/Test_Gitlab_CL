import random
from datetime import date, timedelta

from library import (
    Base, engine, Session,
    Author, Book, Student, ReceivingBook
)

#Я решил насоздавать мусора отдельным файлом
def random_date(days_back=60):
    return date.today() - timedelta(days=random.randint(1, days_back))


def seed():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    session = Session()

    authors = [
        Author(name="Лев", surname="Толстой"),
        Author(name="Фёдор", surname="Достоевский"),
        Author(name="Александр", surname="Пушкин"),
        Author(name="Михаил", surname="Булгаков"),
        Author(name="Эрих", surname="Ремарк"),
    ]
    session.add_all(authors)
    session.commit()

    books = [
        Book(name="Война и мир", count=random.randint(5, 30), release_date=date(1869, 1, 1), author=authors[0]),
        Book(name="Анна Каренина", count=random.randint(4, 30), release_date=date(1877, 1, 1), author=authors[0]),
        Book(name="Преступление и наказание", count=random.randint(5, 30), release_date=date(1866, 1, 1), author=authors[1]),
        Book(name="Идиот", count=random.randint(9, 30), release_date=date(1869, 1, 1), author=authors[1]),
        Book(name="Евгений Онегин", count=random.randint(7, 30), release_date=date(1833, 1, 1), author=authors[2]),
        Book(name="Мастер и Маргарита", count=random.randint(3, 30), release_date=date(1967, 1, 1), author=authors[3]),
        Book(name="Три товарища", count=4, release_date=date(1936, 1, 1), author=authors[4]),
    ]
    session.add_all(books)
    session.commit()

    students = []
    for i in range(20):
        students.append(
            Student(
                name=f"Student{i}",
                surname=f"Test{i}",
                phone="+79" + "".join(str(random.randint(0, 9)) for _ in range(9)),
                email=f"student{i}@test.ru",
                average_score=round(random.uniform(3.0, 5.0), 2),
                scholarship=random.choice([True, False])
            )
        )

    session.add_all(students)
    session.commit()

    records = []

    for _ in range(50):
        book = random.choice(books)
        student = random.choice(students)

        if book.count <= 0:
            continue

        issue_date = random_date()

        record = ReceivingBook(
            book=book,
            student=student,
            date_of_issue=issue_date
        )

        session.add(record)

        if random.random() < 0.7:
            record.date_of_return = issue_date + timedelta(
                days=random.randint(1, 30)
            )
        else:
            record.date_of_return = None

        book.count -= 1
        records.append(record)
    session.commit()

    session.close()
    print("База с мусором на месте :)")


if __name__ == "__main__":
    seed()
