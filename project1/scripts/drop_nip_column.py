import sqlite3

conn = sqlite3.connect('db.sqlite3')
cur = conn.cursor()

# Create new table without nip column
cur.execute("""
CREATE TABLE dosen_new (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama VARCHAR(150),
    nidn VARCHAR(30),
    fakultas VARCHAR(100),
    email VARCHAR(254),
    nomor_hp VARCHAR(20),
    nohp VARCHAR(20),
    alamat TEXT,
    homebase VARCHAR(150),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

# Copy data from old table to new table
cur.execute("""
INSERT INTO dosen_new (id, nama, nidn, fakultas, email, nomor_hp, nohp, alamat, homebase, created_at)
SELECT id, nama, nidn, fakultas, email, nomor_hp, nohp, alamat, homebase, created_at
FROM dosen
""")

# Drop old table
cur.execute("DROP TABLE dosen")

# Rename new table to dosen
cur.execute("ALTER TABLE dosen_new RENAME TO dosen")

conn.commit()
conn.close()

print("Kolom nip berhasil dihapus dari tabel dosen")