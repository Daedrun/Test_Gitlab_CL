from datetime import datetime, date
from sqlalchemy import (
    Column, Integer, String, Float, Boolean,
    Date, DateTime, create_engine, ForeignKey,
    func
)
import csv
from io import TextIOWrapper
from sqlalchemy.ext.associationproxy import association_proxy
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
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

    author_id = Column(
        Integer,
        ForeignKey('authors.id', ondelete='CASCADE'),
        nullable=False
    )

    author = relationship(
        "Author",
        back_populates="books",
        lazy="joined"
    )

    receivings = relationship(
        "ReceivingBook",
        back_populates="book",
        cascade="all, delete-orphan"
    )

    students = association_proxy(
        "receivings",
        "student"
    )

class Author(Base):
    __tablename__ = 'authors'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)

    books = relationship(
        "Book",
        back_populates="author",
        cascade="all, delete-orphan",
        lazy="selectin"
    )

class Student(Base):
    __tablename__ = 'students'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    email = Column(String, nullable=False)
    average_score = Column(Float, nullable=False)
    scholarship = Column(Boolean, nullable=False)

    receivings = relationship(
        "ReceivingBook",
        back_populates="student",
        cascade="all, delete-orphan",
        lazy="selectin"
    )

    books = association_proxy(
        "receivings",
        "book"
    )

    @classmethod
    def with_scholarship(cls, session):
        return session.query(cls).filter(cls.scholarship.is_(True)).all()

    @classmethod
    def with_score_above(cls, session, score):
        return session.query(cls).filter(cls.average_score > score).all()


class ReceivingBook(Base):
    __tablename__ = 'receiving_books'

    id = Column(Integer, primary_key=True)
    book_id = Column(
        Integer,
        ForeignKey('books.id', ondelete='CASCADE'),
        nullable=False
    )

    student_id = Column(
        Integer,
        ForeignKey('students.id', ondelete='CASCADE'),
        nullable=False
    )
    date_of_issue = Column(Date, nullable=False)
    date_of_return = Column(Date)

    book = relationship("Book", back_populates="receivings")
    student = relationship("Student", back_populates="receivings")

    @hybrid_property
    def count_date_with_book(self):
        end_date = self.date_of_return or date.today()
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
        date_of_issue=date.today()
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

    record.date_of_return = date.today()
    book = session.query(Book).get(data['book_id'])
    book.count += 1

    session.commit()
    return jsonify({"status": "Book returned"})

@app.route('/authors/<int:author_id>/books_left', methods=['GET'])
def books_left_by_author(author_id):
    with Session() as session:
        total = session.query(
            func.sum(Book.count)
        ).filter(Book.author_id == author_id).scalar()

        return jsonify({"books_left": total or 0})

@app.route('/students/<int:student_id>/unread_books', methods=['GET'])
def unread_books(student_id):
    with Session() as session:
        student = session.get(Student, student_id)
        if not student:
            return jsonify({"error": "Student not found"}), 404

        authors_ids = {
            book.author_id for book in student.books
        }

        unread = session.query(Book).filter(
            Book.author_id.in_(authors_ids),
            ~Book.students.any(Student.id == student_id)
        ).all()

        return jsonify([
            {"id": b.id, "name": b.name}
            for b in unread
        ])

@app.route('/stats/avg_books_this_month', methods=['GET'])
def avg_books_this_month():
    today = date.today()

    with Session() as session:
        total = session.query(func.count(ReceivingBook.id)).filter(
            func.strftime('%Y-%m', ReceivingBook.date_of_issue)
            == today.strftime('%Y-%m')
        ).scalar()

        students_count = session.query(func.count(Student.id)).scalar()

        avg = total / students_count if students_count else 0
        return jsonify({"average": round(avg, 2)})

@app.route('/stats/popular_book_good_students', methods=['GET'])
def popular_book_good_students():
    with Session() as session:
        result = (
            session.query(Book.name, func.count(ReceivingBook.id).label('cnt'))
            .join(ReceivingBook)
            .join(Student)
            .filter(Student.average_score > 4.0)
            .group_by(Book.id)
            .order_by(func.count(ReceivingBook.id).desc())
            .first()
        )

        if not result:
            return jsonify({})

        return jsonify({"book": result.name})

@app.route('/stats/top_readers', methods=['GET'])
def top_readers():
    year = date.today().year

    with Session() as session:
        students = (
            session.query(
                Student.name,
                Student.surname,
                func.count(ReceivingBook.id).label('cnt')
            )
            .join(ReceivingBook)
            .filter(func.strftime('%Y', ReceivingBook.date_of_issue) == str(year))
            .group_by(Student.id)
            .order_by(func.count(ReceivingBook.id).desc())
            .limit(10)
            .all()
        )

        return jsonify([
            {
                "name": f"{s.name} {s.surname}",
                "books": s.cnt
            }
            for s in students
        ])

@app.route('/students/import', methods=['POST'])
def import_students_csv():
    session = Session()

    if 'file' not in request.files:
        return jsonify({"error": "CSV file not provided"}), 400

    file = request.files['file']

    if not file.filename.endswith('.csv'):
        return jsonify({"error": "Invalid file format"}), 400

    try:
        wrapper = TextIOWrapper(file, encoding='utf-8')
        reader = csv.DictReader(wrapper, delimiter=';')

        students_data = []

        for row in reader:
            students_data.append({
                "name": row["name"],
                "surname": row["surname"],
                "phone": row["phone"],
                "email": row["email"],
                "average_score": float(row["average_score"]),
                "scholarship": row["scholarship"].lower() == "true"
            })

        session.bulk_insert_mappings(Student, students_data)
        session.commit()

    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 400
    finally:
        session.close()

    return jsonify({
        "status": "ok",
        "inserted": len(students_data)
    })

if __name__ == '__main__':
    app.run()