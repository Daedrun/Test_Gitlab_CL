from flask import Flask, request
from flask_restx import Api, Resource, Namespace
from marshmallow import ValidationError

from models import (
    DATA,
    AUTHORS,
    get_all_books,
    get_book_by_id,
    update_book_by_id,
    add_author,
    delete_author_by_id,
    delete_book_by_id,
    init_db,
    add_book,
    get_author_by_id,
)
from schemas import BookSchema, AuthorSchema

app = Flask(__name__)
api = Api(app)

book_ns = Namespace("books")
author_ns = Namespace("author")
api.add_namespace(book_ns, path="/api/books")
api.add_namespace(author_ns, path="/api/author")

@book_ns.route("/")
class BookList(Resource):
    def get(self) -> tuple[list[dict], int]:
        schema = BookSchema()
        return schema.dump(get_all_books(), many=True), 200

    def post(self) -> tuple[dict, int]:
        data = request.json
        schema = BookSchema()
        try:
            book = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400

        book = add_book(book)
        return schema.dump(book), 201


@book_ns.route("/<int:id>")
class Book(Resource):
    def put(self, id: int):
        schema = BookSchema()
        book = get_book_by_id(id)
        if book is None:
            return {"message": "Book not found"}, 404
        try:
            data = schema.load(request.json)
        except ValidationError as exc:
            return exc.messages, 400

        book.title = data["title"]
        book.author_id = data["author_id"]

        update_book_by_id(book)
        return schema.dump(get_book_by_id(id)), 200

    def delete(self, id: int):
        book = get_book_by_id(id)
        if book is None:
            return {"message": "Book not found"}, 404
        delete_book_by_id(id)
        return {"message": "Book terminated :D"}, 200

    def get(self, id: int):
        schema = BookSchema()
        book = get_book_by_id(id)
        if book is None:
            return {"message": "Book not found"}, 404

        return schema.dump(book), 200


@author_ns.route("/")
class AuthorList(Resource):
    def post(self):
        schema = AuthorSchema()
        data = request.json
        try:
            author = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400
        author = add_author(author)
        return schema.dump(author), 201


@author_ns.route("/<int:id>")
class Author(Resource):
    def get(self, id: int):
        schema = AuthorSchema()
        author = get_author_by_id(id)
        if author is None:
            return {"message": "Author not found"}, 404

        return schema.dump(author), 200

    def post(self, id: int):
        schema = AuthorSchema()
        try:
            data = schema.load(request.json)
        except ValidationError as exc:
            return exc.messages, 400

        if get_author_by_id(id):
            return {"message": "Author with this ID already exists"}, 400

        from models import Author as AuthorModel
        author = AuthorModel(
            id=id,
            first_name=data['first_name'],
            second_name=data['second_name'],
            middle_name=data.get('middle_name')
        )

        add_author(author)
        return schema.dump(author), 201

    def delete(self, id: int):
        author = get_author_by_id(id)
        if author is None:
            return {"message": "Author not found"}, 404

        delete_author_by_id(id)
        return {"message": "Author deleted"}, 200


if __name__ == '__main__':
    init_db(initial_records=DATA, initial_records_author=AUTHORS)
    app.run(debug=True)
