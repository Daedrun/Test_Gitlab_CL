from datetime import datetime, date
from sqlalchemy import (
    Column, Integer, String, Float, Boolean,
    Date, DateTime, create_engine
)
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.ext.hybrid import hybrid_property
from flask import Flask, request, jsonify

Base = declarative_base()

engine = create_engine('sqlite:///library.db')
Session = sessionmaker(bind=engine)


class Book(Base):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    count = Column(Integer, default=1)
    release_date = Column(Date, nullable=False)
    author_id = Column(Integer, nullable=False)

class Author(Base):
    __tablename__ = 'authors'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)

class Student(Base):
    __tablename__ = 'students'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    email = Column(String, nullable=False)
    average_score = Column(Float, nullable=False)
    scholarship = Column(Boolean, nullable=False)

    @classmethod
    def with_scholarship(cls, session):
        return session.query(cls).filter(cls.scholarship.is_(True)).all()

    @classmethod
    def with_score_above(cls, session, score):
        return session.query(cls).filter(cls.average_score > score).all()


class ReceivingBook(Base):
    __tablename__ = 'receiving_books'

    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, nullable=False)
    student_id = Column(Integer, nullable=False)
    date_of_issue = Column(Date, nullable=False)
    date_of_return = Column(Date)

    @hybrid_property
    def count_date_with_book(self):
        end_date = self.date_of_return or datetime.now()
        return (end_date - self.date_of_issue).days


app = Flask(__name__)
Base.metadata.create_all(engine)

@app.route('/books', methods=['GET'])
def get_books():
    session = Session()
    books = session.query(Book).all()
    return jsonify([
        {
            "id": b.id,
            "name": b.name,
            "count": b.count,
            "release_date": b.release_date.isoformat()
        }
        for b in books
    ])

@app.route('/debtors', methods=['GET'])
def get_debtors():
    session = Session()
    records = session.query(ReceivingBook).all()

    debtors = [
        r for r in records
        if r.count_date_with_book > 14 and r.date_of_return is None
    ]

    return jsonify([
        {
            "student_id": r.student_id,
            "book_id": r.book_id,
            "days": r.count_date_with_book
        }
        for r in debtors
    ])

@app.route('/issue', methods=['POST'])
def issue_book():
    session = Session()
    data = request.json

    book = session.get(Book, data['book_id'])
    if not book or book.count <= 0:
        return jsonify({"error": "Book unavailable"}), 400

    record = ReceivingBook(
        book_id=data['book_id'],
        student_id=data['student_id'],
        date_of_issue=datetime.now().date()
    )

    book.count -= 1
    session.add(record)
    session.commit()

    return jsonify({"status": "Book issued"})

@app.route('/return', methods=['POST'])
def return_book():
    session = Session()
    data = request.json

    record = session.query(ReceivingBook).filter(
        ReceivingBook.book_id == data['book_id'],
        ReceivingBook.student_id == data['student_id'],
        ReceivingBook.date_of_return.is_(None)
    ).first()

    if not record:
        return jsonify({"error": "No such issue record"}), 400

    record.date_of_return = datetime.now()
    book = session.query(Book).get(data['book_id'])
    book.count += 1

    session.commit()
    return jsonify({"status": "Book returned"})

if __name__ == '__main__':
    app.run()