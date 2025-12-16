# Refactor Checklist

Your refactor is correct if:

- [ ] You have a `create_app()` function (factory) that returns a Flask app
- [ ] SQLAlchemy is defined in `extensions.py` as `db = SQLAlchemy()`
- [ ] You call `db.init_app(app)` inside `create_app()`
- [ ] User routes are in a `users_bp` Blueprint
- [ ] Product routes are in a `products_bp` Blueprint
- [ ] Tables are created in a safe place for this exercise (e.g. in `create_app()` with `app.app_context()`)
- [ ] Endpoints keep the same URL paths OR you added `/api/v1` and updated usage accordingly
- [ ] JSON responses keep the same keys (`items`, `item`, `error`) and status codes (201/400/404/409)
