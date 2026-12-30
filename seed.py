
import sqlite3
import os

os.makedirs("data", exist_ok=True)

connection = sqlite3.connect("data/autovitrin.db")

with open("schema.sql", "r", encoding="utf-8") as file:
    connection.executescript(file.read())

otomobiller = [
    (
        "BMW",
        "320i",
        "Sportif sürüş karakteri ve konforuyla öne çıkan sedan model.",
        "2.0L Benzinli",
        2022
    ),
    (
        "Mercedes-Benz",
        "C200",
        "Konfor ve teknolojiyi bir araya getiren premium sedan.",
        "1.5L Benzinli",
        2023
    ),
    (
        "Audi",
        "A4",
        "Modern tasarımı ve sürüş teknolojileriyle dikkat çeken model.",
        "2.0L TDI Dizel",
        2021
    ),
    (
        "Volkswagen",
        "Golf",
        "Günlük kullanım için tasarlanmış kompakt hatchback otomobil.",
        "1.5L TSI Benzinli",
        2022
    ),
    (
        "Toyota",
        "Corolla",
        "Ekonomik kullanımı ve güvenilirliğiyle bilinen sedan model.",
        "1.8L Hibrit",
        2024
    ),
    (
        "Renault",
        "Megane",
        "Geniş iç hacmi ve dengeli sürüş özellikleriyle öne çıkan model.",
        "1.3L TCe Benzinli",
        2023
    )
]

mevcut_sayi = connection.execute(
    "SELECT COUNT(*) FROM otomobiller"
).fetchone()[0]

if mevcut_sayi == 0:
    connection.executemany(
        """
        INSERT INTO otomobiller (marka, model, aciklama, motor, yil)
        VALUES (?, ?, ?, ?, ?)
        """,
        otomobiller
    )

connection.commit()
connection.close()

print("Örnek otomobiller veritabanına eklendi.")
