import sqlite3
con=sqlite3.connect(":memory:")
cur=con.cursor()
cur.execute("create table users(name text)")
print("created")
