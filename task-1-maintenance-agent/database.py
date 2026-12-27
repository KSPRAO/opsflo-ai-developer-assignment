import sqlite3
from pathlib import Path
from models import ComplaintAnalysis

DEFAULT_DB_PATH = Path(__file__).resolve().parent / "database" / "maintenance.db"


def init_db(db_path: Path = DEFAULT_DB_PATH) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS maintenance_complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                reason TEXT NOT NULL,
                created_at DATETIME NOT NULL
            )
            """
        )
        conn.commit()


def insert_complaint(record: ComplaintAnalysis, db_path: Path = DEFAULT_DB_PATH) -> int:
    init_db(db_path)
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO maintenance_complaints (complaint, category, priority, reason, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                record.complaint,
                record.category,
                record.priority,
                record.reason,
                record.created_at,
            ),
        )
        conn.commit()
        return int(cursor.lastrowid)


def list_complaints(db_path: Path = DEFAULT_DB_PATH) -> list[dict]:
    init_db(db_path)
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT id, complaint, category, priority, reason, created_at
            FROM maintenance_complaints
            ORDER BY id ASC
            """
        ).fetchall()
        return [dict(row) for row in rows]