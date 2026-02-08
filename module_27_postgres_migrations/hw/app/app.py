import time
from sqlalchemy import text
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import requests
import random
from sqlalchemy.dialects.postgresql import ARRAY, JSON

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://admin:admin@db:5432/skillbox_db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

@app.route("/")
def index():
    return "работаем"

class Coffee(db.Model):
    __tablename__ = "coffee"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(200))
    description = db.Column(db.String(200))
    reviews = db.Column(ARRAY(db.String))


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    surname = db.Column(db.String(50), nullable=False)
    patronymic = db.Column(db.String(50), nullable=False)
    address = db.Column(JSON)
    coffee_id = db.Column(
        db.Integer,
        db.ForeignKey("coffee.id")
    )

    coffee = db.relationship("Coffee")

@app.before_first_request
def init_db():
    for i in range(10):
        try:
            db.session.execute(text("SELECT 1"))
            break
        except Exception:
            print(f"DB not ready, retry {i+1}/10...")
            time.sleep(2)
    db.create_all()


def load_coffee():
    response = requests.get(
        "https://dummyjson.com/products/search?q=coffee"
    ).json()

    product = response["products"][0]

    reviews = [
        review["comment"]
        for review in product.get("reviews", [])
    ]

    coffee = Coffee(
        title=product["title"],
        category=product["category"],
        description=product["description"],
        reviews=reviews
    )

    db.session.add(coffee)
    db.session.commit()
    return coffee


def load_users(coffee):
    response = requests.get(
        "https://dummyjson.com/users?limit=10"
    ).json()

    for user_data in response["users"]:
        user = User(
            name=user_data["firstName"],
            patronymic=user_data["patronymic"],
            surname=user_data["surname"],
            address=user_data["address"],
            coffee_id=coffee.id
        )
        db.session.add(user)

    db.session.commit()



@app.route("/users", methods=["POST"])
def add_user():
    data = request.json
    coffee = Coffee.query.order_by(db.func.random()).first()

    user = User(
        name=data["name"],
        surname=data.get("surname"),
        patronymic=data.get("patronymic"),
        address=data.get("address"),
        coffee_id=coffee.id
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({
        "id": user.id,
        "name": user.name,
        "coffee": coffee.title
    })
@app.route("/coffee/reviews")
def unique_reviews():
    result = db.session.execute(text("""
        SELECT DISTINCT unnest(reviews) AS review
        FROM coffee
        """)
    )

    return jsonify([row.review for row in result])

@app.route("/coffee/search")
def search_coffee():
    query = request.args.get("q")
    if not query:
        return jsonify({"error": "Query parameter 'q' is required"}), 400
    results = Coffee.query.filter(Coffee.title.ilike(f"%{query}%")).all()

    return jsonify([
        {
            "id": coffee.id,
            "title": coffee.title,
            "category": coffee.category,
            "description": coffee.description
        }
        for coffee in results
    ])


@app.route("/users/by-country")
def users_by_country():
    country = request.args.get("country")

    users = User.query.filter(
        User.address["country"].astext == country
    ).all()

    return jsonify([
        {
            "id": u.id,
            "name": u.name,
            "country": u.address.get("country")
        }
        for u in users
    ])


if __name__ == "__main__":
    app.run()