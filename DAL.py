import sqlite3
from typing import List, Optional, Dict, Any, Tuple

import os

# Get the absolute path to the database file
DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "projects.db"))

def _get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    """Create the projects table if it doesn't exist."""
    with _get_conn() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS projects (
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                image_file_name TEXT NOT NULL
            );
            """
        )
        conn.commit()

def list_projects() -> List[Dict[str, Any]]:
    with _get_conn() as conn:
        rows = conn.execute("SELECT rowid as id, title, description, image_file_name FROM projects").fetchall()
        return [dict(r) for r in rows]

def get_project(project_id: int) -> Optional[Dict[str, Any]]:
    with _get_conn() as conn:
        row = conn.execute("SELECT title, description, image_file_name FROM projects WHERE rowid = ?", (project_id,)).fetchone()
        return dict(row) if row else None

def add_project(title: str, description: str, image_file_name: str) -> int:
    with _get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO projects (title, description, image_file_name) VALUES (?, ?, ?)",
            (title, description, image_file_name),
        )
        conn.commit()
        return cur.lastrowid

def update_project(project_id: int, title: str, description: str, image_file_name: str) -> bool:
    with _get_conn() as conn:
        cur = conn.execute(
            "UPDATE projects SET title = ?, description = ?, image_file_name = ? WHERE rowid = ?",
            (title, description, image_file_name, project_id),
        )
        conn.commit()
        return cur.rowcount > 0

def delete_project(project_id: int) -> bool:
    with _get_conn() as conn:
        cur = conn.execute("DELETE FROM projects WHERE rowid = ?", (project_id,))
        conn.commit()
        return cur.rowcount > 0
