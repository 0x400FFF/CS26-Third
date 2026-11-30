import sqlite3
from contextlib import contextmanager


class Database:
    def __init__(self, path: str):
        self.path: str = path
        self.sql_con: sqlite3.Connection | None = None

    def connect(self) -> None:
        self.sql_con = sqlite3.connect(self.path)
        self.sql_con.row_factory = sqlite3.Row
        _ = self.sql_con.execute("PRAGMA foreign_keys = ON")

    def close(self) -> None:
        if self.sql_con:
            self.sql_con.close()
            self.sql_con = None

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc, tb):
        if self.sql_con:
            if exc_type is None:
                self.sql_con.commit()
            else:
                self.sql_con.rollback()
        self.close()

    # Thin helpers

    def execute(self, sql: str, params: tuple = ()) -> sqlite3.Cursor:
        return self.sql_con.execute(sql, params)

    def fetchone(self, sql: str, params: tuple = ()):
        return self.execute(sql, params).fetchone()

    def fetchall(self, sql: str, params: tuple = ()):
        return self.execute(sql, params).fetchall()

    @contextmanager
    def transaction(self):
        try:
            yield self.sql_con
            self.sql_con.commit()
        except Exception:
            self.sql_con.rollback()
            raise
