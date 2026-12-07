a_kalite = 0
b_kalite = 0
hurda = 0

while True:
    sicaklik = float(input("Batarya sıcaklığını gir: "))

    if sicaklik == -1:
        print("Vardiya sonlandırılıyor")
        break

    if sicaklik > 80:
        print("KRİTİK UYARI: Termal kaçak (patlama) riski! Üretim bandı acilen durduruldu!")
        break

    voltaj = float(input("Hücre voltajını gir: "))
    saflik = int(input("Kimyasal saflık oranını gir: "))

    if voltaj <= 0 or saflik < 0 or saflik > 100:
        print("Sensör okuma hatası! Bu hücre atlanıyor")
        continue

    if saflik >= 98 and voltaj >= 3.6 and voltaj <= 4.2:
        print("A Kalite: Uzun Menzil Onaylı (BMW ve Mercedes Performans Serisi)")
        a_kalite += 1

    elif saflik >= 90 and voltaj >= 3.2 and voltaj <= 4.2:
        print("B Kalite: Standart Şehir İçi Araç Onaylı")
        b_kalite += 1

    else:
        print("Reddedildi: Kimyasal geri dönüşüm için BASF tesisine gönderiliyor.")
        hurda += 1

print("Vardiya Sonu Raporu")
print("a Kalite:", a_kalite)
print("b Kalite:", b_kalite)
print("Hurda:", hurda)
print("Toplam incelenen hücre:", a_kalite + b_kalite + hurda)