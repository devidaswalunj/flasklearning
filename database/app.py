
from flask import *
import sqlite3

app = Flask(__name__)


# Display Add Employee Form
@app.route("/add")
def add():
    return render_template("add.html")


# Insert Employee Data
@app.route('/insert', methods=["POST"])
def insert():

    id = request.form['id']
    name = request.form['name']
    salary = request.form['salary']

    con = sqlite3.connect('employeedb.db')
    cur = con.cursor()

    q = 'INSERT INTO employeetable(id, name, sal) VALUES(?,?,?)'

    cur.execute(q, (id, name, salary))

    con.commit()
    con.close()

    return "Insert successfully"


# Display All Employee Records
@app.route('/')
@app.route('/empview')
def empview():

    con = sqlite3.connect('employeedb.db')
    con.row_factory = sqlite3.Row

    cur = con.cursor()

    cur.execute("SELECT * FROM employeetable")

    employees = cur.fetchall()

    con.close()

    return render_template('empview.html', employees=employees)

@app.route("/delete")
def delete():
    return render_template("delete.html")

@app.route("/deleterecord",methods=['POST'])
def deleterecord():
    id=request.form['id']
    con = sqlite3.connect('employeedb.db')
    cur = con.cursor()
    cur.execute("delete from employeetable where id=?",(id,))
    con.commit()
    con.close()
    resp=make_response("<a href='/empview'>Employee information</a>")
    return resp

@app.route("/update/<int:id>")
def update(id):
    con = sqlite3.connect('employeedb.db')
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("select * from employeetable where id=?",(id,))
    employees = cur.fetchone()
    con.close()
    if employees is None:
        return "record not found"
    return render_template('update.html', employees=employees)

@app.route("/updaterecord",methods=['POST'])
def updaterecord():
    id=request.form['id']
    name=request.form['name']
    salary=request.form['salary']
    con = sqlite3.connect('employeedb.db')
    cur = con.cursor()
    cur.execute("update employeetable set name=?, sal=? where id=?",(name,salary,id))
    con.commit()
    con.close()
    return redirect('/empview')


if __name__ == '__main__':
    app.run(debug=True)
