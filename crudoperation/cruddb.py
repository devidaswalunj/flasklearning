import sqlite3

con = sqlite3.connect('cruddb.db')
# con.execute('''
#     CREATE TABLE IF NOT EXISTS registertable (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name VARCHAR(20) NOT NULL,
#         age INT NOT NULL,
#         email VARCHAR(20) NOT NULL,
#         contact INT NOT NULL,
#         password TEXT
#     )
# ''')

employeetable='create table if not exists employeetable(id INT PRIMARY KEY, name VARCHAR(20) NOT NULL, sal INT NOT NULL )'
con.execute(employeetable)
con.commit()
con.close()