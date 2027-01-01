
import sqlite3
import hashlib
import secrets
import hmac
import re

from pathlib import Path
from contextlib import contextmanager


class AuthManager:

    DB_PATH = Path(__file__).resolve().parent / "seam_users.db"

    HASH_NAME = "sha256"
    ITERATIONS = 600_000
    SALT_SIZE = 32

    def __init__(self):
        self.initialize_database()

    @contextmanager
    def _database_connection(self):

        connection = sqlite3.connect(self.DB_PATH)

        try:
            with connection:
                yield connection
        finally:
            connection.close()

    def initialize_database(self):

        with self._database_connection() as connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE COLLATE NOCASE,
                    salt TEXT NOT NULL,
                    password_hash TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def _hash_password(self, password, salt):

        return hashlib.pbkdf2_hmac(
            self.HASH_NAME,
            password.encode("utf-8"),
            salt,
            self.ITERATIONS
        )

    def register_user(self, username, password):

        username = username.strip()

        if not re.fullmatch(r"[A-Za-z0-9_]{3,32}", username):
            return False, "Invalid username format."

        if len(password) < 8:
            return False, "Password must contain at least 8 characters."

        salt = secrets.token_bytes(self.SALT_SIZE)
        password_hash = self._hash_password(password, salt)

        try:
            with self._database_connection() as connection:

                connection.execute("""
                    INSERT INTO users (username, salt, password_hash)
                    VALUES (?, ?, ?)
                """, (
                    username,
                    salt.hex(),
                    password_hash.hex()
                ))

            return True, "Account created successfully."

        except sqlite3.IntegrityError:
            return False, "That username is already registered."

    def authenticate_user(self, username, password):

        username = username.strip()

        with self._database_connection() as connection:

            user = connection.execute("""
                SELECT salt, password_hash
                FROM users
                WHERE username = ?
            """, (username,)).fetchone()

        if user is None:
            return False

        salt = bytes.fromhex(user[0])
        stored_hash = bytes.fromhex(user[1])

        entered_hash = self._hash_password(password, salt)

        return hmac.compare_digest(
            stored_hash,
            entered_hash
        )
