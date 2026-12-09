import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="karpagam@2007"
)
cur = conn.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS final_project")
cur.execute("USE final_project")

cur.execute("""
CREATE TABLE IF NOT EXISTS departments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    dept_name VARCHAR(100) UNIQUE
)
""")

cur.execute("DELETE FROM departments")
depts = ['Roads', 'Water Supply', 'Electricity', 'Sanitation', 'Public Works', 'Others']
for d in depts:
    cur.execute("INSERT INTO departments (dept_name) VALUES (%s)", (d,))

cur.execute("""
CREATE TABLE IF NOT EXISTS grievances (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255),
    description TEXT,
    dept_id INT,
    priority VARCHAR(50),
    latitude DOUBLE,
    longitude DOUBLE,
    status VARCHAR(50) DEFAULT 'Pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (dept_id) REFERENCES departments(id)
)
""")

conn.commit()
print("SUCCESS DA! Tables created!")
conn.close()