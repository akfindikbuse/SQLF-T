# Veritabanı bağlantı ve sorgu fonksiyonları
# sqlite3 ile veritabanı işlemlerini burada yaz

import sqlite3
import os
DB_YOLU = "sqlfit.db"
#Veritabanı bağlantısı oluşturur ve bağlantıyı döndürür.
def get_db():
    conn = sqlite3.connect(DB_YOLU)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON') #Foreign Key kısıtlamalarını aktif et
    return conn
def tum_antrenmanlari_listele():
        conn = get_db()
        try:
            rows = conn.execute('SELECT * FROM ANTRENMANLAR ORDER BY tarih DESC').fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close() 
# Her durumda bağlantı kapatılır
#Veritabanından belirli bir tarih aralığında antrenmanları çekip json formatında döndürür.
def antrenman_getir(antrenman_id):
    conn = get_db()
    try:
      row = conn.execute('SELECT * FROM ANTRENMANLAR WHERE id=?',
        (antrenman_id,)).fetchone()
      return dict(row) if row else None
    finally:
     conn.close()
#Veritabanına yeni antrenman ekler.
def  antrenman_ekle(spor_id, tarih, spor_suresi, kalori):
    conn = get_db()
    try:
        conn.execute(
            'INSERT INTO ANTRENMANLAR (spor_id, tarih, spor_suresi, kalori) VALUES (?,?,?,?)',(spor_id, tarih, spor_suresi, kalori)),
        conn.commit()
    except  Exception as e:
        raise Exception(f'Antrenman eklenemedi:{e})')
    finally:
        conn.close()
#Veritabanında antrenman güncellemesi yapar.
def antrenman_guncelle(spor_id, tarih, spor_suresi, kalori,antrenman_id):
    conn = get_db()
    try:
        conn.execute(
            'UPDATE antrenmanlar SET spor_id=?, tarih=?, spor_suresi=?,kalori=? WHERE id=?',(spor_id, tarih, spor_suresi, kalori,antrenman_id))
        conn.commit()
    finally:
        conn.close()
def antrenman_sil(antrenman_id):
    conn = get_db()
    try:
        conn.execute('DELETE FROM ANTRENMANLAR WHERE id=?', (antrenman_id,))
        conn.commit()
    except Exception as e:
        raise Exception(f'Antrenman silinemedi: {e}')
    finally:
        conn.close()
#Veritabanından sporları çekip json formatında döndürür.
def tum_sporlar_getir():
    conn = get_db()
    try:
        rows = conn.execute('SELECT * FROM SPORLAR').fetchall()
        return [dict(r) for r in rows]
    except Exception as e:
        print(f"Hata:Sporlar getirilirken bir hata oluştu {e}")
        return []
    finally:
        conn.close()
#Veritabanından kullanıcıları çekip json formatında döndürür.
def kullanici_getir():
    conn = get_db()
    try:
        row = conn.execute('SELECT * FROM KULLANICI').fetchall()
        return dict(row) if row else None
    except Exception as e:
        print(f"Hata: {e}")
        return None
    finally:
        conn.close()