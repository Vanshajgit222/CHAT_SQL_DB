import sqlite3

# Connect to sqlite
connection = sqlite3.connect("student.db")

# Create a cursor object to insert record, create table
cursor = connection.cursor()

# Create a table
table_info = """
CREATE TABLE IF NOT EXISTS STUDENT (
    NAME VARCHAR(25),
    CLASS VARCHAR(25),
    SECTION VARCHAR(25),
    MARKS INT
)
"""

cursor.execute(table_info)

# Execute some records
cursor.execute("INSERT INTO STUDENT VALUES ('Krish', 'Machine', 'A', 90)")
cursor.execute("INSERT INTO STUDENT VALUES ('Vanshaj', 'Data', 'D', 67)")
cursor.execute("INSERT INTO STUDENT VALUES ('Rameesh', 'Movie', 'B', 55)")
cursor.execute("INSERT INTO STUDENT VALUES ('Sharma', 'English', 'C', 76)")
cursor.execute("INSERT INTO STUDENT VALUES ('Mishra', 'Physics', 'A', 96)")

# Display all the records
print("The inserted records are:")
data = cursor.execute("SELECT * FROM STUDENT")
for row in data:
    print(row)

# Commit your changes to the database
connection.commit()
connection.close()
