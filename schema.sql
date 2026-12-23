
CREATE TABLE IF NOT EXISTS KULLANICI(
  ad_soyad TEXT NOT NULL,
  boy REAL NOT NULL,
  kilo REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS SPORLAR(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  spor_adi TEXT NOT NULL,
  saatlik_kalori INTEGER  NOT NULL,
  hedef_bolge TEXT  NOT NULL
);
CREATE TABLE IF NOT EXISTS ANTRENMANLAR (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  spor_id INTEGER NOT NULL,
  tarih TEXT NOT NULL,
  spor_suresi INTEGER NOT NULL,
  kalori INTEGER NOT NULL,
  FOREIGN KEY (spor_id) REFERENCES SPORLAR(id)
);
CREATE TABLE IF NOT EXISTS ANTRENMAN_ETKILERI(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  antrenman_id INTEGER NOT NULL,
  onceki_ruh_hali INTEGER NOT NULL,
  sonraki_ruh_hali INTEGER NOT NULL,
  hava_durumu TEXT NOT NULL,
  muzik_var_mi TEXT NOT NULL,
  FOREIGN KEY (antrenman_id) REFERENCES ANTRENMANLAR(id)
);
INSERT INTO SPORLAR(spor_adi,saatlik_kalori,hedef_bolge)VALUES 
('Tenis',450,'Tüm vücut'),
('Yüzme',500,'Tüm vücut'),
('İp atlama',600,'Kardiyo'),
('Bisiklet sürme',400,'Tüm vücut'),
('Yürüyüş',250,'Alt vücut'),
('Koşu',600,'Kardiyo'),
('Pilates',300,'Core bölgesi'),
('Horon',350,'Kardiyo');
INSERT INTO KULLANICI(ad_soyad,boy,kilo)VALUES 
('Deniz',1.75,72.5);