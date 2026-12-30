
CREATE TABLE IF NOT EXISTS otomobiller (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    marka TEXT NOT NULL,
    model TEXT NOT NULL,
    aciklama TEXT NOT NULL,
    motor TEXT,
    yil INTEGER,
    olusturma DATETIME DEFAULT CURRENT_TIMESTAMP
);
