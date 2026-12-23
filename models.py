
SPOR_KATSAYILARI={
    "Tenis":8,
    "Yüzme":7,
    "İp Atlama":6,
    "Bisiklet Sürme":5,
    "Koşu":4,
    "Yürüyüş":3,
    "Pilates":2,
    "Horon":1, 
}
SPOR_SURESİ={
    0:"Belirtilmemiş",
    1:"Hafif(0-30dk)⏱️",
    2:"Orta(30-60dk)⌛",
    3:"Uzun(60-90dk)🔥",
    4:"Maraton(90dk+)"
}
RUH_HALLERİ={
    0:"Belirtilmemiş",
    1:"Çok Bitkin/Kötü😩",
    2:"Yorgun🥱",
    3:"Normal🙂",
    4:"Enerjik/Motive🤩",
    5:"Mükemmel🥳",
}
HAVA_DURUMU_SİMGELERİ={
    0:"Belirtilmemiş",
    1:"Güneşli☀️",
    2:"Bulutlu⛅",
    3:"Yağmurlu🌧️",
    4:"Rüzgarlı🌬️",
}
MUZIK_VAR_MI={
    0:"Belirtilmemiş",
    1:"Var",
    2:"Yok",
}
HEDEF_BOLGELER={
    1:"Kardiyo",
    2:"Tüm Vücut",
    3:"Core Bölgesi",
}
class  Kullanici:
    def __init__(self,ad_soyad,boy,kilo):
        self.ad_soyad=ad_soyad
        self.boy=boy
        self.kilo=kilo
    def __vucut_kitle_endeksi__(self):
        return self.kilo/(self.boy**2)
    def __repr__(self):
        return f"<Kullanici={self.ad_soyad}>"
        
        

class Sporlar:
    def __init__(self,id,spor_adi,saatlik_kalori,hedef_bölge):
        self.id=id
        self.spor_adi=spor_adi
        self.saatlik_kalori=saatlik_kalori
        self.hedef_bölge=hedef_bölge
        
    def __repr__(self):
        return f"<Sporlar={self.spor_adi} >"    
class Antrenmanlar:
    def __init__(self,id,spor_id,tarih,spor_süresi,kalori):
        self.id=id
        self.spor_id=spor_id
        self.tarih=tarih
        self.spor_süresi=spor_süresi
        self.kalori=kalori
    def motivasyon_uret(self):
        if self.spor_süresi<=0:
            return "Spor süresi belirtilmemiş"
        elif self.spor_süresi<=30:
            return "Hafif bir antrenman yaptın şekerim, devam et🙃!"
        elif 30<=self.spor_süresi<=60:
            return "Antrenman tam kıvamına gelmeye başladı, harika🏃‍♀️!" 
        elif 60<=self.spor_süresi<=90:
            return "Harika bir antrenman yapmışsın,süpersin💞!"
        elif self.spor_süresi>90:
            return "VAAOV Bu antrenman da ne böylee en iyi versiyona adım adım🦾!"
            
    def __repr__(self):
        return f"<Antrenmanlar={self.tarih} >"   
class AntrenmanEtkileri:
    def __init__(self,id,antrenman_id,onceki_ruh_hali,sonraki_ruh_hali,hava_durumu,muzik_var_mi):
        self.id=id
        self.antrenman_id=antrenman_id
        self.onceki_ruh_hali=onceki_ruh_hali
        self.sonraki_ruh_hali=sonraki_ruh_hali
        self.hava_durumu=hava_durumu
        self.muzik_var_mi=muzik_var_mi
    def __repr__(self):
        return f"<AntrenmanEtkileri={self.sonraki_ruh_hali}>"    
        

        
        
        