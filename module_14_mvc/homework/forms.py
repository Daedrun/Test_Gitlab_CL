from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import InputRequired


class BookForm(FlaskForm):
    book_title = StringField(
        label='Book title',
        validators=[InputRequired()]
    )
    author_name = StringField(
        label='Author full name',
        validators=[InputRequired()]
    )
    submit = SubmitField('Add new book')
