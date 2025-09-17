import sqlite3

con = sqlite3.connect('mycompany.db')
cObj = con.cursor()

cObj.execute("CREATE TABLE IF NOT EXISTS employees(id INTEGER PRIMARY KEY, name TEXT, salary REAL, department TEXT, position TEXT)")
con.commit()

def insert_value(id,name,salary,department,position):
    cObj.execute("INSERT INTO employees VALUES(?,?,?,?,?)",(2,'Nita',80000,'CSS','Designer'))
    con.commit()

def update_department(dep,id):
    cObj.execute("UPDATE employees SET department= ? WHERE id=?",('CSS',2))
    con.commit()

def sql_fetch():
    cObj.execute("SELECT * FROM employees")
    result = cObj.fetchall()
    print(result)

def delete_all():
    cObj.execute("DELETE FROM employees")
    con.commit()

delete_all()

cObj.close()
con.close()