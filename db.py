import sqlite3

def init_db():
    conn = sqlite3.connect("packalyzer.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS products
                 (id INTEGER PRIMARY KEY,
                  title TEXT,
                  image_url TEXT,
                  compliance_score REAL,
                  missing_fields TEXT)""")
    conn.commit()
    conn.close()

def save_product(title, image_url, score, missing):
    conn = sqlite3.connect("packalyzer.db")
    c = conn.cursor()
    c.execute("INSERT INTO products (title, image_url, compliance_score, missing_fields) VALUES (?, ?, ?, ?)",
              (title, image_url, score, ",".join(missing)))
    conn.commit()
    conn.close()

def fetch_all():
    conn = sqlite3.connect("packalyzer.db")
    c = conn.cursor()
    c.execute("SELECT * FROM products")
    rows = c.fetchall()
    conn.close()
    return rows
