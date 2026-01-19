from marshmallow import Schema, fields, validates, ValidationError, post_load, validates_schema


from models import get_book_by_title, Book, Author, get_author_by_name


class BookSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True)
    author_id = fields.Int(required=True)

    @validates('title')
    def validate_title(self, title: str, **kwargs) -> None:
        if get_book_by_title(title) is not None:
            raise ValidationError(
                'Book with title "{title}" already exists, '
                'please use a different title.'.format(title=title)
            )

    @post_load
    def create_book(self, data: dict, **kwargs) -> Book:
        return Book(**data)

class AuthorSchema(Schema):
    id = fields.Int(dump_only=True)
    first_name = fields.Str(required=True)
    second_name = fields.Str(required=True)
    middle_name = fields.Str(allow_none=True)

    @validates_schema
    def validate_unique_author(self, data, **kwargs):
        first_name = data.get("first_name")
        second_name = data.get("second_name")

        if get_author_by_name(first_name, second_name) is not None:
            raise ValidationError(
                {
                    "first_name": [
                        f'Author "{first_name} {second_name}" already exists.'
                    ]
                }
            )