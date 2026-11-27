import sqlite3
from pathlib import Path


DEFAULT_DATABASE_PATH = Path(__file__).resolve().parent / "vault.db"


class Database:
    def __init__(self, database_path=None):
        self.database_path = Path(database_path) if database_path is not None else DEFAULT_DATABASE_PATH
        self.database_path.parent.mkdir(parents=True, exist_ok=True)

        self.connection = sqlite3.connect(self.database_path)
        self.cursor = self.connection.cursor()
        self.create_table()

    def create_table(self):
        try:
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS passwords
                (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    website TEXT NOT NULL,
                    username TEXT NOT NULL,
                    password TEXT NOT NULL
                )
                """
            )
        except sqlite3.DatabaseError as exc:
            if "file is not a database" in str(exc).lower():
                self._recreate_database()
            else:
                raise

        self.connection.commit()

    def close(self):
        try:
            if self.connection is not None:
                self.connection.close()
        except sqlite3.Error:
            pass
        finally:
            self.connection = None
            self.cursor = None

    def __del__(self):
        self.close()

    def _recreate_database(self):
        self.close()

        if self.database_path.exists():
            self.database_path.unlink()

        self.connection = sqlite3.connect(self.database_path)
        self.cursor = self.connection.cursor()

        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS passwords
            (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                website TEXT NOT NULL,
                username TEXT NOT NULL,
                password TEXT NOT NULL
            )
            """
        )
        self.connection.commit()

    def add_password(self, website, username, password):
        self.cursor.execute(
            """
            INSERT INTO passwords
            (website, username, password)
            VALUES (?, ?, ?)
            """,
            (website, username, password),
        )

        self.connection.commit()

    def get_all(self):
        self.cursor.execute(
            """
            SELECT id, website, username, password
            FROM passwords
            ORDER BY website
            """
        )

        return self.cursor.fetchall()

    def delete(self, record_id):
        self.cursor.execute(
            "DELETE FROM passwords WHERE id=?",
            (record_id,),
        )

        self.connection.commit()

    def update(self, record_id, website, username, password):
        self.cursor.execute(
            """
            UPDATE passwords
            SET
                website=?,
                username=?,
                password=?
            WHERE id=?
            """,
            (
                website,
                username,
                password,
                record_id,
            ),
        )

        self.connection.commit()