import sqlite3
connection = sqlite3.connect('test.sqlite')
cursor = connection.cursor()
cursor.execute("DROP TABLE product;")
cursor.execute("""CREATE TABLE product (id INTEGER PRIMARY KEY AUTOINCREMENT
UNIQUE NOT NULL, name TEXT, price INTEGER)""")
cursor.execute("INSERT INTO product (name, price) VALUES ('Printer' , 1000)")
cursor.execute("INSERT INTO product (name, price) VALUES ('Keyboard' , 200)")
connection.commit()
cursor.execute("SELECT * from product")
print(cursor.fetchall())
connection.close()
