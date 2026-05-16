#import flask tools
from flask import Flask, render_template, request, redirect

#import SQLite db
import sqlite3

#create db
def create_database():
    #connect db
    connection = sqlite3.connect('database.db')
    #create cursor
    cursor = connection.cursor()
    #create student table
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS students(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   name TEXT,
                   admission_number TEXT,
                   course TEXT,
                   fees_paid REAL,
                   balance REAL
                   )
                   ''')
    #save changes
    connection.commit()
    #close db
    connection.close()
#run db function
create_database()

#create web application
app = Flask(__name__)

#Home page function
@app.route('/')
def home():
    #open index.html
    return render_template('index.html')

#Save Function
@app.route('/add_student', methods = ['GET','POST'])
def add_student():

    #Check whether form was submitted 
    if request.method == "POST":
        #Get data from form
        student_name = request.form['name']
        admission_number = request.form['admission']
        course = request.form['course']
        fees_paid = request.form['fees_paid']
        balance = request.form['balance']

        #connect to db
        connection = sqlite3.connect('database.db')

        #create cursor
        cursor = connection.cursor()

        #save student into db
        cursor.execute('''
            INSERT INTO students(name, admission_number, course,
                       fees_paid, balance)
                       
                       VALUES(?, ?, ?, ?, ?)
                       ''',(student_name,
                            admission_number,
                            course,
                            fees_paid,
                            balance))
        #save changes
        connection.commit()
        #close db
        connection.close()
        #Return to home page
        return redirect('/students')
    
#Open add student page
    return render_template('add_student.html')
#View Function
@app.route('/students')
def students():
    #connect to db
    connection = sqlite3.connect('database.db')
    #create cursor
    cursor = connection.cursor()
    #get every student
    cursor.execute('SELECT * FROM students')
    #store records
    student_records = cursor.fetchall()
    
    #close db
    connection.close()

    #open student page
    return render_template('students.html',
                           student_records=student_records)

#Delete function
@app.route('/delete_student/<int:id>')
def delete_student(id):

    #Connect to db
    connection = sqlite3.connect('database.db')

    #Create cursor
    cursor = connection.cursor()

    #Delete student by ID
    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (id,)
    )

    #Save changes
    connection.commit()
    #close db
    connection.close()

    #Return to student page
    return redirect('/students')

#Function to update student record
@app.route('/edit_student/<int:id>',methods=['GET', 'POST'])
def edit_student(id):

    #Connect to db
    connection = sqlite3.connect('database.db')

    #Create cursor
    cursor = connection.cursor()

    if request.method == 'POST':

        #Get data that is up to date
        student_name = request.form['name']
        admission_number = request.form['admission']
        course = request.form['course']
        fees_paid = request.form['fees_paid']
        balance = request.form['balance']

        #Update the db
        cursor.execute("""
            UPDATE students
                       
            SET
            name = ?,
            admission_number = ?,
            course = ?,
            fees_paid = ?,
            balance = ?
                       
            WHERE id = ?
            """, (
                student_name,
                admission_number,
                course,
                fees_paid,
                balance,
                id
        ))
        
        #Save changes
        connection.commit()

        #close db
        connection.close()

        #Return to student page
        return redirect('/students')
    
    #Get student data
    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (id,)
    )

    student = cursor.fetchone()

    #Close db
    connection.close()
    #Open the editting page
    return render_template(
        'edit_student.html',
        student=student
    )

#Function to search for student
@app.route('/search',methods=['GET', 'POST'])

def search():

    results = []

    #if search
    if request.method == 'POST':

        keyword = request.form['keyword']

        #Connect to db
        connection = sqlite3.connect('database.db')

        cursor = connection.cursor()

        #Search by name or admission no
        cursor.execute("""
            SELECT * FROM students
                       
            WHERE name LIKE ?
            OR admission_number LIKE ?
        """, (
            '%' + keyword + '%',
            '%' + keyword + '%'
        ))

        results = cursor.fetchall()

        connection.close()

    return render_template(
        'search.html',
        results=results
    )

if __name__ == '__main__':
    #run website
    app.run(debug = 'True')
    