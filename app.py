from flask import Flask
from flask_mysqldb import MySQL

app = Flask(__name__)

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''  # Leave blank if no password
app.config['MYSQL_DB'] = 'schools_db'

mysql = MySQL(app)

@app.route('/add_student')
def add_student():
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO students (name, grade, attendance) VALUES (%s, %s, %s)", 
                ('Aarav', 'Grade 5', 10))
    mysql.connection.commit()
    cur.close()
    return "✅ Student added successfully!"
    
if __name__ == '__main__':
    app.run(debug=True)
