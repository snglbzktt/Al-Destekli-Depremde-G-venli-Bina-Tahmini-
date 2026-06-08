import csv
import random

dosya_adi = "bina_deprem_veriseti.csv"
basliklar = ["bina_yasi", "kat_sayisi", "zemin_tipi", "beton_kalitesi", "etiket"]

# İlk başta gönderdiğiniz orijinal 20 satırlık veri havuzu
orijinal_veri = [
    [5,4,1,1,1], [35,8,0,0,0], [8,3,1,1,1], [40,10,0,0,0], [12,5,1,1,1],
    [25,7,0,1,0], [2,6,1,1,1], [30,9,0,0,0], [15,4,1,0,0], [28,8,1,0,0],
    [4,5,1,1,1], [32,6,0,1,0], [7,3,1,1,1], [45,12,0,0,0], [10,4,1,1,1],
    [22,7,0,1,0], [3,5,1,1,1], [38,9,0,0,0], [14,5,1,1,1], [27,8,0,0,0]
]

with open(dosya_adi, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(basliklar)
    
    # Önce orijinal verileri yazıyoruz
    for satir in orijinal_veri:
        writer.writerow(satir)
        
    # Kalan 480 satırı kurallı sentetik veriyle 500'e tamamlıyoruz
    for _ in range(480):
        bina_yasi = random.randint(1, 50)
        kat_sayisi = random.randint(1, 15)
        
        # Kurallı atama mantığı (Genç binalar ve sağlam zemin/beton = Güvenli (1))
        if bina_yasi <= 12 and kat_sayisi <= 5:
            zemin_tipi = random.choice([0, 1])
            beton_kalitesi = 1 if zemin_tipi == 1 else random.choice([0, 1])
            etiket = 1 if (zemin_tipi == 1 and beton_kalitesi == 1) else 0
        else: # Yaşlı veya çok katlı binalar genellikle daha riskli (0)
            zemin_tipi = random.choice([0, 1])
            beton_kalitesi = random.choice([0, 1]) if zemin_tipi == 1 else 0
            etiket = 0 if (bina_yasi > 25 or beton_kalitesi == 0) else random.choice([0, 1])
            
        writer.writerow([bina_yasi, kat_sayisi, zemin_tipi, beton_kalitesi, etiket])

print("-> 500 satırlık Deprem Veri Seti başarıyla oluşturuldu!")