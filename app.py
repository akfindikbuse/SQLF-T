# Ana Flask uygulaması
from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
import os
from models import Antrenmanlar  # DÜZELTME: 'from odev.models' değil 'from models'
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "sqlfit.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "schema.sql")

# Veritabanı ile uygulama arasında bağlantı kurmak için kullanılır.( Sq lite ile veri tabanı baglantısı sağlar ve verileri sözlük formatında döndürür.)
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    with open(SCHEMA_PATH, mode="r", encoding="utf-8") as f:
        conn.cursor().executescript(f.read())
    conn.commit()
    conn.close()


# Veritabanı hiç yoksa tabloları oluşturur.
if not os.path.exists(DB_PATH):
    init_db()
    print("Veritabanı uygun şekilde sıfırdan oluşturuldu.")


# Ana sayfa
@app.route("/")
def index():
    return render_template("index.html")


# DÜZELTME: Bu route index() içine gömülmüştü, dışarı çıkarıldı
@app.route("/antrenmanlar", methods=["GET"])
def antrenmanları_listele():
    conn = get_db()
    try:
        rows = conn.execute("SELECT * FROM ANTRENMANLAR").fetchall()
        return jsonify([dict(r) for r in rows])
    except Exception as e:
        return jsonify(
            {"hata": "Üzgünüm antrenmanlar listelenirken bir sorun oluştu: " + str(e)}
        ), 500
    finally:
        conn.close()


# Veritabanına yeni antrenman ekler.Eğer ekleme başarılı olursa 201 kodu döndürür.
# Eğer başarısız olursa 400 kodu döndürür.
@app.route("/antrenman_ekle", methods=["POST"])
def antrenman_ekle():
    veri = request.get_json()
    conn = get_db()
    try:
        conn.execute(
            "INSERT INTO ANTRENMANLAR (spor_id,tarih,spor_suresi,kalori) VALUES (?,?,?,?)",
            (veri["spor_id"], veri["tarih"], veri["spor_suresi"], veri["kalori"]),
        )
        conn.commit()
        motivasyon = Antrenmanlar(
            None, veri["spor_id"], veri["tarih"], veri["spor_suresi"], veri["kalori"]
        )
        ozel_mesaj = motivasyon.motivasyon_uret()
        print(ozel_mesaj)
        return jsonify({"mesaj": ozel_mesaj}), 201
    except Exception as e:
        return jsonify(
            {"hata": "Antrenman kaydedilemedi lütfen tekrar deneyiniz: " + str(e)}
        ), 400
    finally:
        conn.close()


# Veritabanına antrenman detayları ekler.
@app.route("/durum_detayi_ekle", methods=["POST"])
def durum_detayi_ekle():
    veri = request.get_json()
    conn = get_db()
    try:
        sql = """INSERT INTO ANTRENMAN_ETKILERI 
                 (antrenman_id, onceki_ruh_hali, sonraki_ruh_hali, hava_durumu, muzik_var_mi) 
                 VALUES (?, ?, ?, ?, ?)"""
        conn.execute(
            sql,
            (
                veri["antrenman_id"],
                veri["onceki_ruh_hali"],
                veri["sonraki_ruh_hali"],
                veri["hava_durumu"],
                veri["muzik_var_mi"],
            ),
        )
        conn.commit()
        return jsonify({"mesaj": "Detaylar başarıyla kaydedildi!"}), 201
    except Exception as e:
        return jsonify(
            {"hata": "Detaylar kaydedilirken bir sorun oluştu: " + str(e)}
        ), 400
    finally:
        conn.close()


# Veritabanından antrenman siler.
@app.route("/antrenman_sil/<int:antrenman_id>", methods=["DELETE"])
def antrenman_sil(antrenman_id):
    conn = get_db()
    try:
        conn.execute("DELETE FROM ANTRENMANLAR WHERE id=?", (antrenman_id,))
        conn.commit()
        return jsonify({"mesaj": "Antrenman başarıyla silindi!"})
    except Exception as e:
        return jsonify(
            {"hata": "Antrenman silinemedi lütfen tekrar deneyiniz: " + str(e)}
        ), 400
    finally:
        conn.close()


# Veritabanında antrenman güncellemesi yapar.
@app.route("/antrenman_guncelle/<int:antrenman_id>", methods=["PUT"])
def antrenman_guncelle(antrenman_id):
    veri = request.get_json()
    conn = get_db()
    try:
        conn.execute(
            "UPDATE ANTRENMANLAR SET spor_id=?, tarih=?, spor_suresi=?, kalori=? WHERE id=?",
            (
                veri["spor_id"],
                veri["tarih"],
                veri["spor_suresi"],
                veri["kalori"],
                antrenman_id,
            ),
        )
        conn.commit()
        return jsonify({"mesaj": "Antrenman güncellendi!"}), 200
    except Exception as e:
        return jsonify({"hata": str(e)}), 400
    finally:
        conn.close()


# Veritabanından sporları çekip json formatında geri döndürür.
@app.route("/sporlar", methods=["GET"])
def sporlar_getir():
    conn = get_db()
    try:
        rows = conn.execute("SELECT * FROM SPORLAR").fetchall()
        return jsonify([dict(r) for r in rows])
    except Exception as e:
        return jsonify({"hata": "Sporlar getirilirken bir sorun oluştu: " + str(e)})
    finally:
        conn.close()


@app.route("/istatistik", methods=["GET"])
def istatistik():
    conn = get_db()
    try:
        rows = conn.execute("SELECT * FROM ANTRENMANLAR").fetchall()
        if not rows:
            return jsonify({"hata": "Henüz antrenman kaydı bulunamadı!"}), 404
        df = pd.DataFrame([dict(r) for r in rows])
        df["tarih"] = pd.to_datetime(df["tarih"], errors="coerce")
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        df.groupby("spor_id")["kalori"].sum().plot(
            kind="bar", ax=axes[0][0], color="#f72585"
        )
        axes[0][0].set_title("Spora Göre Toplam Kalori")
        axes[0][0].set_xlabel("Spor ID")
        axes[0][0].set_ylabel("Kalori")
        df.groupby("spor_id")["spor_suresi"].sum().plot(
            kind="bar", ax=axes[0][1], color="#7209b7"
        )
        axes[0][1].set_title("Spora Göre Toplam Süre")
        axes[0][1].set_xlabel("Spor ID")
        axes[0][1].set_ylabel("Dakika")
        weekly = df.dropna(subset=["tarih"]).copy()
        weekly["hafta"] = (
            weekly["tarih"].dt.to_period("W").apply(lambda p: p.start_time)
        )
        weekly_grouped = weekly.groupby("hafta")["kalori"].sum().sort_index()
        if weekly_grouped.empty:
            axes[1][0].text(
                0.5,
                0.5,
                "Tarih verisi bulunamadı",
                ha="center",
                va="center",
                transform=axes[1][0].transAxes,
            )
        else:
            weekly_grouped.plot(kind="line", marker="o", ax=axes[1][0], color="#4cc9f0")
        axes[1][0].set_title("Haftaya Göre Yakılan Kalori")
        axes[1][0].set_xlabel("Hafta")
        axes[1][0].set_ylabel("Kalori")
        axes[1][0].tick_params(axis="x", rotation=45)
        df.groupby("spor_id")["id"].count().plot(
            kind="bar", ax=axes[1][1], color="#4361ee"
        )
        axes[1][1].set_title("Spora Göre Antrenman Sayısı")
        axes[1][1].set_xlabel("Spor ID")
        axes[1][1].set_ylabel("Antrenman Sayısı")
        plt.tight_layout()
        buf = io.BytesIO()
        plt.savefig(buf, format="png")
        buf.seek(0)
        img_base64 = base64.b64encode(buf.read()).decode("utf-8")
        plt.close()
        return jsonify({"grafik": img_base64})
    except Exception as e:
        return jsonify({"hata": str(e)}), 500
    finally:
        conn.close()




# Uygulamayı başlatır.
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, port=port)
