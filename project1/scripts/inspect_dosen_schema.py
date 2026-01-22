import sqlite3

conn = sqlite3.connect('db.sqlite3')
cur = conn.cursor()
print('\n-- TABLE SQL --')
row = cur.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name='dosen'").fetchone()
print(row[0] if row else 'No table named dosen')
print('\n-- PRAGMA table_info(dosen) --')
print(list(cur.execute("PRAGMA table_info('dosen')")))
print('\n-- TABLE ROW COUNT --')
try:
    cnt = cur.execute("SELECT COUNT(*) FROM dosen").fetchone()[0]
    print(cnt)
except Exception as e:
    print('Error counting rows:', e)
conn.close()
