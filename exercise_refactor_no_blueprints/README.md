# Exercise — Refactor a Flask app into Blueprints + Application Factory

You are given a working Flask API implemented **in a single file** (`app.py`).
Your job is to refactor it into a clean structure using:

- **Blueprints** (one per domain/resource)
- **Application factory** (`create_app()`)
- An `extensions.py` module for shared extensions (SQLAlchemy, etc.)

## Part A — Run the starter app (as-is)

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

## Starter API Endpoints

### Health
- `GET /health`

### Users
- `GET  /users`
- `POST /users`  body: `{"email": "a@b.com", "password": "secret"}`
- `GET  /users/<int:user_id>`

### Products
- `GET  /products`
- `POST /products` body: `{"name": "Keyboard", "price_cents": 4999}`
- `GET  /products/<int:product_id>`

## Part B — Refactor requirements

### Target structure (recommended)
```text
app/
  __init__.py        # create_app()
  config.py
  extensions.py      # db init
  models.py
  routes/
    users.py         # users_bp
    products.py      # products_bp
wsgi.py              # entrypoint
```

### Rules
1. **No routes in `app/__init__.py`** except maybe `/health`.
2. Put user routes in a `users` blueprint.
3. Put product routes in a `products` blueprint.
4. Use an **application factory** `create_app()`.
5. Use `extensions.py` to store `db = SQLAlchemy()` and init it inside the factory.
6. Keep the same behavior and responses (same JSON keys + status codes).

### Bonus
- Add `/api/v1` prefix for blueprints
- Add JSON error handlers (`400/404`)

## Quick manual tests (curl)
```bash
curl -s http://127.0.0.1:5000/health

curl -s -X POST http://127.0.0.1:5000/users   -H "Content-Type: application/json"   -d '{"email":"a@b.com","password":"secret"}'

curl -s http://127.0.0.1:5000/users

curl -s -X POST http://127.0.0.1:5000/products   -H "Content-Type: application/json"   -d '{"name":"Keyboard","price_cents":4999}'

curl -s http://127.0.0.1:5000/products
```
