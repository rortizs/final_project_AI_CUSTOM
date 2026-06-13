import os
import sqlite3
from datetime import datetime
from pathlib import Path


class SqliteContextStore:
    def __init__(self, db_path: str = None):
        if db_path is None:
            project_root = Path(__file__).resolve().parents[1]
            db_dir = project_root / "data"
            db_dir.mkdir(parents=True, exist_ok=True)
            db_path = str(db_dir / "cag_context.db")

        self.db_path = db_path
        self._ensure_db()

    def _get_conn(self):
        return sqlite3.connect(self.db_path)

    def _ensure_db(self):
        conn = self._get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS contexts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT NOT NULL,
                    key TEXT NOT NULL,
                    value TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.commit()
        finally:
            conn.close()

    def save(self, user_id: str, key: str, value: str):
        now = datetime.utcnow().isoformat()
        conn = self._get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO contexts (user_id, key, value, created_at) VALUES (?, ?, ?, ?)",
                (user_id, key, value, now),
            )
            conn.commit()
            return cur.lastrowid
        finally:
            conn.close()

    def list_for_user(self, user_id: str):
        conn = self._get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT id, user_id, key, value, created_at FROM contexts WHERE user_id = ? ORDER BY id",
                (user_id,),
            )
            rows = cur.fetchall()
            items = []
            for r in rows:
                items.append({
                    'id': r[0],
                    'user_id': r[1],
                    'key': r[2],
                    'value': r[3],
                    'created_at': r[4],
                })
            return items
        finally:
            conn.close()
