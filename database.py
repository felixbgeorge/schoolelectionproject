import sqlite3

conn = sqlite3.connect('database.db')

# Candidates table
conn.execute('''
CREATE TABLE IF NOT EXISTS candidates(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    class_name TEXT,
    roll TEXT,
    votes INTEGER DEFAULT 0
)
''')

# Voters table
conn.execute('''
CREATE TABLE IF NOT EXISTS voters(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT,
    roll TEXT,
    class_name TEXT
)
''')

conn.close()

print("Database Created Successfully")