from flask import *
import sqlite3

app = Flask(__name__)


def create_table():
    con = sqlite3.connect('cruddb.db')
    con.execute('''
        CREATE TABLE IF NOT EXISTS registertable (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(20) NOT NULL,
            age INT NOT NULL,
            email VARCHAR(20) NOT NULL,
            contact INT NOT NULL,
            password TEXT
        )
    ''')
    con.execute('''
        CREATE TABLE IF NOT EXISTS employeetable (
            id INT PRIMARY KEY,
            name VARCHAR(20) NOT NULL,
            sal INT NOT NULL
        )
    ''')
    con.commit()
    con.close()


create_table()


@app.route('/')
def registerpage():
    return render_template("register.html")


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        nm = request.form.get('name')
        ag = request.form.get('age')
        em = request.form.get('email')
        cn = request.form.get('contact')
        pw = request.form.get('password')
        cpw = request.form.get('confirm_password')

        if pw != cpw:
            return "Password does not match"

        con = sqlite3.connect('cruddb.db')

        query = '''
        INSERT INTO registertable
        (name, age, email, contact, password)
        VALUES (?, ?, ?, ?, ?)
        '''

        con.execute(query, (nm, ag, em, cn, pw))
        con.commit()
        con.close()

        return redirect(url_for('login'))

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')

    email = request.form.get('email')
    password = request.form.get('password')

    con = sqlite3.connect('cruddb.db')
    cur = con.cursor()

    query = "SELECT * FROM registertable WHERE email=? AND password=?"

    cur.execute(query, (email, password))
    data = cur.fetchone()
    con.close()

    if data:
        return redirect('/home')
    else:
        return "Invalid Email or Password"


# Display All Employee Records
@app.route('/empview')
@app.route('/home')
def home():
    con = sqlite3.connect('cruddb.db')
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT * FROM employeetable")
    employees = cur.fetchall()
    con.close()

    return render_template('home.html', employees=employees)


# Display Add Employee Form
@app.route('/addemployee')
def addemployee():
    return render_template("addemployee.html")


# Insert Employee Data
@app.route('/insert', methods=["POST"])
def insert():
    id = request.form['id']
    name = request.form['name']
    salary = request.form['salary']

    con = sqlite3.connect('cruddb.db')
    cur = con.cursor()

    q = 'INSERT INTO employeetable(id, name, sal) VALUES(?,?,?)'
    cur.execute(q, (id, name, salary))

    con.commit()
    con.close()

    return redirect('/home')


# Display Update Employee Form
@app.route("/update/<int:id>")
def update(id):
    con = sqlite3.connect('cruddb.db')
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT * FROM employeetable WHERE id=?", (id,))
    employees = cur.fetchone()
    con.close()
    if employees is None:
        return "record not found"
    return render_template('update.html', employees=employees)


# Update Employee Record
@app.route("/updaterecord", methods=['POST'])
def updaterecord():
    id = request.form['id']
    name = request.form['name']
    salary = request.form['salary']

    con = sqlite3.connect('cruddb.db')
    cur = con.cursor()
    cur.execute("UPDATE employeetable SET name=?, sal=? WHERE id=?", (name, salary, id))
    con.commit()
    con.close()
    return redirect('/home')


# Delete Employee Record
@app.route("/delete/<int:id>")
def delete(id):
    con = sqlite3.connect('cruddb.db')
    cur = con.cursor()
    cur.execute("DELETE FROM employeetable WHERE id=?", (id,))
    con.commit()
    con.close()
    return redirect('/home')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
