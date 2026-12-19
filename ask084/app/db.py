"""Database helper. One MySQL connection is opened per web request."""
import mysql.connector
from flask import g, current_app


def get_db():
    """Return this request's connection (open it if needed)."""
    if "db" not in g:
        g.db = mysql.connector.connect(
            host=current_app.config["DB_HOST"],
            user=current_app.config["DB_USER"],
            password=current_app.config["DB_PASSWORD"],
            database=current_app.config["DB_NAME"],
        )
    return g.db


def close_db(error=None):
    """Close the connection when the request ends."""
    db = g.pop("db", None)
    if db is not None and db.is_connected():
        db.close()


def fetch_one(sql, params=()):
    """Run a SELECT and return one row as a dict (or None)."""
    cur = get_db().cursor(dictionary=True)
    cur.execute(sql, params)       # %s placeholders = parameterised query (NFR-05)
    row = cur.fetchone()
    cur.close()
    return row


def fetch_all(sql, params=()):
    """Run a SELECT and return a list of dicts."""
    cur = get_db().cursor(dictionary=True)
    cur.execute(sql, params)
    rows = cur.fetchall()
    cur.close()
    return rows


def execute(sql, params=()):
    """Run one INSERT/UPDATE/DELETE, commit it, return the new row id."""
    db = get_db()
    cur = db.cursor()
    cur.execute(sql, params)
    db.commit()
    new_id = cur.lastrowid
    cur.close()
    return new_id


def init_app(app):
    app.teardown_appcontext(close_db)
