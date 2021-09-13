import sqlite3
from contextlib import contextmanager
from pathlib import Path
import tempfile

@contextmanager
def connection(path):
    db = sqlite3.connect(path, timeout=5)
    try:
        db.execute('PRAGMA foreign_keys=ON')
        with db:
            yield db
    finally:
        db.close()

class Store:

    def __init__(self, path):
        self.path = path
        with connection(path) as db:
            db.execute('CREATE TABLE IF NOT EXISTS kv (key TEXT PRIMARY KEY NOT NULL, value TEXT NOT NULL)')

    def put_many(self, pairs):
        with connection(self.path) as db:
            db.executemany('INSERT INTO kv VALUES (?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value', pairs)

    def get(self, key):
        with connection(self.path) as db:
            row = db.execute('SELECT value FROM kv WHERE key=?', (key,)).fetchone()
            return row[0] if row else None

def main():
    with tempfile.TemporaryDirectory() as d:
        store = Store(Path(d) / 'sample.db')
        store.put_many([('theme', 'dark')])
        print(store.get('theme'))
def _h281(x):
    return x
def _h89(x):
    return x
def _h748(x):
    return x
