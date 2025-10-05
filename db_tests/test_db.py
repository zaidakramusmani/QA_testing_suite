import sqlite3
import pytest

@pytest.fixture
def setup_db():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, email TEXT)")
    cursor.execute("INSERT INTO users (name, email) VALUES ('Alice', 'alice@test.com')")
    cursor.execute("INSERT INTO users (name, email) VALUES ('Bob', 'bob@test.com')")
    conn.commit()
    yield cursor
    conn.close()

def test_user_insert(setup_db):
    setup_db.execute("INSERT INTO users (name, email) VALUES ('Charlie', 'charlie@test.com')")
    setup_db.execute("SELECT * FROM users WHERE name='Charlie'")
    result = setup_db.fetchone()
    assert result[1] == "Charlie"

def test_user_retrieve(setup_db):
    setup_db.execute("SELECT * FROM users WHERE name='Alice'")
    result = setup_db.fetchone()
    assert result[2] == "alice@test.com"
