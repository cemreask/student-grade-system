notlar = []
ders_isimleri = []

while True:

    print("\n--- ÖĞRENCİ SİSTEMİ ---")
    print("1 - Ders ve not ekle")
    print("2 - Sonuçları göster")
    print("3 - En yüksek / en düşük")
    print("4 - Çıkış")

    secim = input("Seçiminiz: ")

    # ders ekle
    if secim == "1":

        ders_sayi = int(input("Kaç ders ekleyeceksiniz?: "))

        for i in range(1, ders_sayi + 1):

            print(f"\n{i}. Ders")

            ders_isim = input("Ders adı: ")

            vize = int(input("Vize: "))
            final = int(input("Final: "))

            ortalama = (vize * 0.40) + (final * 0.60)

            if ortalama >= 60:
                not_kullan = ortalama
                print("Geçtin:", ortalama)
            else:
                but = int(input("Büt notu: "))

                if but >= 60:
                    not_kullan = but
                    print("Geçtin (büt):")
                else:
                    not_kullan = but
                    print("Kaldın")

            notlar.append(not_kullan)
            ders_isimleri.append(ders_isim)
            
            with open("notlar.txt", "a", encoding="utf-8") as dosya:
                dosya.write(f"{ders_isim} - {not_kullan}\n")

        print("\nDersler eklendi!")

    # sonuclar
    elif secim == "2":

        if len(notlar) == 0:
            print("Henüz ders girilmedi!")
        else:
            toplam = sum(notlar)
            ort = toplam / len(notlar)

            print("\n--- SONUÇ ---")
            print("Dönem Ortalaması:", ort)

    # en yuksek/en dusuk
    elif secim == "3":

        if len(notlar) == 0:
            print("Henüz veri yok!")
        else:
            en_yuksek = max(notlar)
            en_dusuk = min(notlar)

            print("En yüksek:", en_yuksek)
            print("En düşük:", en_dusuk)

    # cikis
    elif secim == "4":
        print("Çıkış yapılıyor...")
        break

    else:
        print("Geçersiz seçim!")