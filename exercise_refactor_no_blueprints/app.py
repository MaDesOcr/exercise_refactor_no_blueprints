import os
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash
from dotenv import load_dotenv

# ---------------------------------------------------------
# Starter app (single file, no blueprints, no app factory).
#
# Exercise goal:
# - refactor into Blueprints + Application Factory
# - move SQLAlchemy instance into an extensions.py module
# - keep the API behavior identical (URLs, JSON shape, status codes)
# ---------------------------------------------------------

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-change-me")
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///dev.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# ----------------------------
# Models (kept here on purpose)
# ----------------------------

class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)

    def to_dict(self):
        return {"id": self.id, "email": self.email}

class Product(db.Model):
    __tablename__ = "products"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    price_cents = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        return {"id": self.id, "name": self.name, "price_cents": self.price_cents}

# Create tables on startup (simple for teaching; migrations out of scope)
with app.app_context():
    db.create_all()

# ----------------------------
# Routes (also all in one file)
# ----------------------------

@app.get("/health")
def health():
    return jsonify(status="ok")

# Users
@app.get("/users")
def list_users():
    users = User.query.order_by(User.id.asc()).all()
    return jsonify(items=[u.to_dict() for u in users])

@app.post("/users")
def create_user():
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    if not email or not password:
        return jsonify(error="email_and_password_required"), 400

    if User.query.filter_by(email=email).first():
        return jsonify(error="email_already_used"), 409

    user = User(email=email, password_hash=generate_password_hash(password))
    db.session.add(user)
    db.session.commit()
    return jsonify(item=user.to_dict()), 201

@app.get("/users/<int:user_id>")
def get_user(user_id: int):
    user = db.session.get(User, user_id)
    if not user:
        return jsonify(error="not_found"), 404
    return jsonify(item=user.to_dict())

# Products
@app.get("/products")
def list_products():
    products = Product.query.order_by(Product.id.asc()).all()
    return jsonify(items=[p.to_dict() for p in products])

@app.post("/products")
def create_product():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    price_cents = data.get("price_cents")

    if not name or not isinstance(price_cents, int) or price_cents < 0:
        return jsonify(error="name_and_non_negative_price_cents_required"), 400

    product = Product(name=name, price_cents=price_cents)
    db.session.add(product)
    db.session.commit()
    return jsonify(item=product.to_dict()), 201

@app.get("/products/<int:product_id>")
def get_product(product_id: int):
    product = db.session.get(Product, product_id)
    if not product:
        return jsonify(error="not_found"), 404
    return jsonify(item=product.to_dict())

if __name__ == "__main__":
    app.run(debug=True)
