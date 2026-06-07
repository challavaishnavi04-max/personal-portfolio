import sqlite3

conn = sqlite3.connect("portfolio.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    description TEXT
)
""")

cursor.execute("""
INSERT INTO projects (title, description)
VALUES
('AI Music Generator', 'Generate music using Python')
""")

cursor.execute("""
INSERT INTO projects (title, description)
VALUES
('FAQ Chatbot', 'Simple chatbot using Python')
""")

conn.commit()
conn.close()

print("Database Created Successfully!")