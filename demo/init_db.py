import sqlite3

conn = sqlite3.connect("feedback.db")
c = conn.cursor()

# Delete old tables and data
c.execute("DROP TABLE IF EXISTS feedback")
c.execute("DROP TABLE IF EXISTS students")

# Create students table
c.execute("""
CREATE TABLE students(
    student_id TEXT PRIMARY KEY,
    name TEXT,
    password TEXT
)
""")

# Create feedback table
c.execute("""
CREATE TABLE feedback(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    giver_id TEXT,
    receiver_id TEXT,
    rating INTEGER,
    comment TEXT
)
""")

# Students data
c.execute("INSERT INTO students VALUES('0051','Rohith','1234')")
c.execute("INSERT INTO students VALUES('0006','Siddhartha','1234')")
c.execute("INSERT INTO students VALUES('0050','charan','1234')")
c.execute("INSERT INTO students VALUES('7686','Eshwar','1234')")
c.execute("INSERT INTO students VALUES('86586','Bharat','1234')")
c.execute("INSERT INTO students VALUES('25362','karam','1234')")
c.execute("INSERT INTO students VALUES('23413','Pranadeep','1234')")
c.execute("INSERT INTO students VALUES('23456','sunith','1234')")
c.execute("INSERT INTO students VALUES('b230199','M.Rakesh','1234')")
c.execute("INSERT INTO students VALUES('b230239','aravind','1234')")
c.execute("INSERT INTO students VALUES('b230258','srikar','1234')")
c.execute("INSERT INTO students VALUES('b230280','koushik','1234')")
c.execute("INSERT INTO students VALUES('b230297','shravan','1234')")
c.execute("INSERT INTO students VALUES('b230298','madhav','1234')")
c.execute("INSERT INTO students VALUES('b230321','abinay','1234')")
conn.commit()
conn.close()

print("Database created successfully!")