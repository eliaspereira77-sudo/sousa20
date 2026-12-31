
import sqlite3, json
from pathlib import Path
class SousaDB:
    def __init__(self, db_path='data/sousa_state.db'):
        Path('data').mkdir(exist_ok=True)
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self._init_db()
    def _init_db(self):
        self.conn.executescript("""
            CREATE TABLE IF NOT EXISTS state (key TEXT PRIMARY KEY, value TEXT);
            CREATE TABLE IF NOT EXISTS execution_log (id INTEGER PRIMARY KEY AUTOINCREMENT, agent_name TEXT, action TEXT, status TEXT, details TEXT, executed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
            CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, task_name TEXT, payload TEXT, status TEXT DEFAULT 'PENDING', created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
        """)
        self.conn.commit()
    def set_state(self, key, value):
        self.conn.execute("INSERT OR REPLACE INTO state (key, value) VALUES (?, ?)", (key, str(value)))
        self.conn.commit()
    def get_state(self, key):
        row = self.conn.execute("SELECT value FROM state WHERE key=?", (key,)).fetchone()
        return row['value'] if row else None
    def log_execution(self, agent, action, status, details=''):
        self.conn.execute("INSERT INTO execution_log (agent_name, action, status, details) VALUES (?,?,?,?)", (agent, action, status, details))
        self.conn.commit()
    def enqueue_task(self, task_name, payload='{}'):
        cur = self.conn.execute("INSERT INTO tasks (task_name, payload) VALUES (?,?)", (task_name, payload))
        self.conn.commit()
        return cur.lastrowid
    def get_pending_tasks(self, limit=10):
        return [dict(r) for r in self.conn.execute("SELECT * FROM tasks WHERE status='PENDING' LIMIT ?", (limit,)).fetchall()]
    def execute(self, sql, params=()): return self.conn.execute(sql, params)
    def close(self): self.conn.close()
