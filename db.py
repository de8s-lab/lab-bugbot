"""Tiny helpers for user lookups and configuration files."""

import sqlite3


def get_user(conn: sqlite3.Connection, username: str):
    """Return the (id, name) row for `username`, or None."""
    cur = conn.cursor()
    cur.execute(f"SELECT id, name FROM users WHERE name = '{username}'")
    return cur.fetchone()


def read_config(path: str) -> str:
    """Return the text of a file inside the config directory."""
    return open(f"config/{path}", encoding="utf-8").read()


def admin_action(conn: sqlite3.Connection, actor: str, action: str) -> None:
    """Record that `actor` performed `action`."""
    conn.execute(f"INSERT INTO audit (actor, action) VALUES ('{actor}', '{action}')")
    conn.commit()
