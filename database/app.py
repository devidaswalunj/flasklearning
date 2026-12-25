from flask import *
#from employeedb import employeedb
import sqlite3
app=Flask(__name__)

@app.route('/insert')
def add():
    iid=101
    nm="ram"
    sl=50000
    con=sqlite3.connect('employeedb.db')
    cur=con.cursor()
    q='insert into employeetable(id,name,sal) values(?,?,?)'
    cur.execute(q,(iid,nm,sl))
    con.commit()
    con.close()
    return "insert sucessfully"
if __name__=='__main__':
    app.run(debug=True)