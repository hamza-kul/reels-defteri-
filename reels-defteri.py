konular = []
sureler = []
durumlar = []

while True:
    print("1-ekle")
    print("2-listele")
    print("3-guncelle")
    print("4-sil")
    print("0-cikis")
    secim = input("Seçiminizi yapınız (0-4): ").strip()

    if secim == "0":
        break
    elif secim == "1":
        video_konusu = input("video'nun konusunu giriniz:")
        video_suresi = int(input("video suresini saniye olarak giriniz:"))
        video_durumu = input("videonuzunun taslak veya reels'mi olacağını giriniz: ")
        konular.append(video_konusu)
        sureler.append(video_suresi)
        durumlar.append(video_durumu)
        print("eklendi")
    elif secim == "2":
        if len(konular) == 0:
            print("Henüz kayıt yok.")
        else:
            for i, konu in enumerate(konular, start=1):
                print(f"{i}. {konu} - {sureler[i - 1]} sn [{durumlar[i - 1]}]")
    elif secim == "3":
        if len(durumlar) == 0:
            print("Güncellenecek kayıt yok.")
        else:
            sira = int(input("Sıra no: "))
            indeks = sira - 1

            if indeks >= 0 and indeks < len(durumlar):
                yeni_durum = input("Yeni durum (taslak/seslendirildi/hazır): ").strip()
                durumlar[indeks] = yeni_durum
                print("Güncellendi.")
            else:
                print("Geçersiz sıra no.")
    elif secim == "4":
        if len(konular) == 0:
            print("Silinecek kayıt yok.")
        else:
            sira = int(input("Silinecek sıra no: "))
            indeks = sira - 1

            if indeks >= 0 and indeks < len(konular):
                konular.pop(indeks)
                sureler.pop(indeks)
                durumlar.pop(indeks)
                print("Silindi.")
            else:
                print("Geçersiz sıra no.")
    else:
        print("Geçersiz seçim.")
