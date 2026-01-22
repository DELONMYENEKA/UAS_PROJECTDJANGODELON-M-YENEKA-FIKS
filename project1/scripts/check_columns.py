import sqlite3

conn = sqlite3.connect('db.sqlite3')
cur = conn.cursor()
cur.execute("PRAGMA table_info('mahasiswa_mahasiswa')")
cols = cur.fetchall()
print('Columns:')
for c in cols:
    print(c)
conn.close()
