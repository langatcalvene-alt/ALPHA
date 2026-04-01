import sqlite3

# Connect to database (or create one if it doesn’t exist)
conn = sqlite3.connect("simple.db")

# Create a cursor object to execute SQL commands
cursor = conn.cursor()

# Create a table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    grade TEXT
)
""")

# Insert data into the table
cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", ("Alice", 20, "A"))
cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", ("Bob", 22, "B"))

# Commit changes
conn.commit()

# Retrieve data
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

# Display results
for row in rows:
    print(row)

# Close connection
conn.close()