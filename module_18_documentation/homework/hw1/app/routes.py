from flask import Flask, request
from flask_restx import Api, Resource, Namespace, fields
from marshmallow import ValidationError
import json
from pathlib import Path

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

DOCS_PATH = Path(__file__).parent / "author_doc.json"

with open(DOCS_PATH, encoding="utf-8") as f:
    AUTHOR_DOC = json.load(f)

book_model = book_ns.model(
    "Book",
    {
        "id": fields.Integer(readonly=True),
        "title": fields.String(required=True, example="Foundation"),
        "author_id": fields.Integer(required=True, example=2),
    },
)


@book_ns.route("/")
class BookList(Resource):

    @book_ns.marshal_with(book_model, as_list=True)
    @book_ns.response(404, "Book not found")
    def get(self) -> tuple[list[dict], int]:
        schema = BookSchema()
        return schema.dump(get_all_books(), many=True), 200

    @book_ns.expect(book_model, validate=True)
    @book_ns.marshal_with(book_model, code=201)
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

    @book_ns.response(404, "Book not found")
    @book_ns.expect(book_model, validate=True)
    @book_ns.marshal_with(book_model)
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

    @book_ns.response(200, "Book terminated :D")
    @book_ns.response(404, "Book not found")
    def delete(self, id: int):
        book = get_book_by_id(id)
        if book is None:
            return {"message": "Book not found"}, 404
        delete_book_by_id(id)
        return {"message": "Book terminated :D"}, 200

    @book_ns.marshal_with(book_model)
    @book_ns.response(404, "Book not found")
    def get(self, id: int):
        schema = BookSchema()
        book = get_book_by_id(id)
        if book is None:
            return {"message": "Book not found"}, 404

        return schema.dump(book), 200


@author_ns.route("/")
class AuthorList(Resource):
    @author_ns.doc(
        description="Create new author",
        body={
            "first_name": "Exemplename",
            "second_name": "Exemplesecondname",
            "middle_name": "Exemplemiddlename",
        },
        responses={
            201: "Author created",
            400: "Validation error",
        },
    )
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
    @author_ns.doc(**AUTHOR_DOC["get"])
    def get(self, id: int):
        schema = AuthorSchema()
        author = get_author_by_id(id)
        if author is None:
            return {"message": "Author not found"}, 404

        return schema.dump(author), 200

    @author_ns.doc(**AUTHOR_DOC["post"])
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

    @author_ns.doc(**AUTHOR_DOC["delete"])
    def delete(self, id: int):
        author = get_author_by_id(id)
        if author is None:
            return {"message": "Author not found"}, 404

        delete_author_by_id(id)
        return {"message": "Author deleted"}, 200


if __name__ == '__main__':
    init_db(initial_records=DATA, initial_records_author=AUTHORS)
    app.run(debug=True)
