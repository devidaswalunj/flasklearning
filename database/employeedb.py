import sqlite3

con=sqlite3.connect('employeedb.db')

print("create succesfully")
employeetable='create table if not exists employeetable(id INT PRIMARY KEY, name VARCHAR(20) NOT NULL, sal INT NOT NULL )'
con.execute(employeetable)

con.close()