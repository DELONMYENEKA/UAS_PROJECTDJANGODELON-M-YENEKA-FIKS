import sqlite3

conn = sqlite3.connect('db.sqlite3')
cur = conn.cursor()

cols = cur.execute("PRAGMA table_info('dosen')").fetchall()
print('Kolom yang ada di tabel dosen:')
print('-' * 60)
for i, col in enumerate(cols):
    col_name = col[1]
    col_type = col[2]
    print(f'{i+1}. {col_name:20} ({col_type})')
print('-' * 60)
print(f'Total: {len(cols)} kolom')
conn.close()
