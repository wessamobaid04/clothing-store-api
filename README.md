# Clothing Store API

A team university project: a FastAPI and MongoDB back end for a clothing store, with simple HTML pages that call it.

## Features

- Registration and login with bcrypt-hashed passwords and JWT tokens
- Products by category (men, women, children)
- Routes for users, carts and orders

| Path | Contents |
| --- | --- |
| `app/routers/` | API routes |
| `app/auth/` | Password hashing and tokens |
| `app/static/` | HTML pages (open them in a browser) |
| `models.py`, `database.py` | Pydantic models and the MongoDB connection |

## Run it

```bash
pip install -r requirements.txt
export JWT_SECRET="a-long-random-string"
export MONGO_URI="mongodb://localhost:27017"
uvicorn app.main:app --reload
```

The API docs are at `http://localhost:8000/docs`.

## Known limits

This is coursework and is not finished:

- Several order and cart routes do not await the async database driver or treat documents as objects, so they need fixing.
- Routes do not check the token yet, and the user models still include the password hash.
- The admin page calls `/admin/users`, which does not exist in the API.
- Product photos are not included.
