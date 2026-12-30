
from flask import Flask, render_template, request, jsonify
import sqlite3
import os

app = Flask(__name__)

DATABASE = os.path.join(app.root_path, "data", "autovitrin.db")


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


@app.route("/")
def anasayfa():
    connection = get_db_connection()
    sayi = connection.execute(
        "SELECT COUNT(*) FROM otomobiller"
    ).fetchone()[0]
    connection.close()

    return render_template("anasayfa.html", sayi=sayi)


@app.route("/otomobiller")
def otomobiller():
    return render_template("icerikler.html")


@app.route("/ekle")
def otomobil_ekle():
    return render_template("ekle.html")


@app.route("/hakkinda")
def hakkinda():
    return render_template("hakkinda.html")


@app.route("/api/otomobiller", methods=["GET"])
def otomobilleri_getir():
    connection = get_db_connection()

    otomobiller = connection.execute(
        "SELECT * FROM otomobiller ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return jsonify([dict(otomobil) for otomobil in otomobiller])


@app.route("/api/otomobiller", methods=["POST"])
def otomobil_ekle_api():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"hata": "Geçerli bir JSON gönderilmelidir."}), 400

    marka = data.get("marka", "").strip()
    model = data.get("model", "").strip()
    aciklama = data.get("aciklama", "").strip()
    motor = data.get("motor", "").strip()
    yil = data.get("yil", "").strip()

    if not marka or not model or not aciklama:
        return jsonify({
            "hata": "Marka, model ve açıklama alanları zorunludur."
        }), 400

    try:
        yil = int(yil) if yil else None
    except ValueError:
        return jsonify({"hata": "Üretim yılı sayı olmalıdır."}), 400

    connection = get_db_connection()

    connection.execute(
        """
        INSERT INTO otomobiller (marka, model, aciklama, motor, yil)
        VALUES (?, ?, ?, ?, ?)
        """,
        (marka, model, aciklama, motor, yil)
    )

    connection.commit()
    connection.close()

    return jsonify({"mesaj": "Otomobil başarıyla eklendi."}), 201


if __name__ == "__main__":
    app.run(debug=True)
