bakiye = 1000

while True:
    print("\n--- Ana Menu ---")
    print("1 - Para Yatir")
    print("2 - Para Cek")
    print("3 - Cikis")

    secim = input("yapmak istediginiz islemi secin (1-3): ")    

    if secim == "1":
        miktar = int(input("yatirmak istediginiz tutar: "))
        if miktar > 0:
            bakiye += miktar
            print(miktar, "para yatirildi. yeni bakiye:", bakiye, "turk lirasi")
        else:
            print("gecersiz tutar!")

    elif secim == "2":
        miktar = int(input("cekmek istediginiz tutar: "))
        if miktar > bakiye:
            print("yetersiz bakiye!")
        elif miktar <= 0:
            print("gecersiz tutar!")
        else:
            bakiye -= miktar
            print(miktar, "parayi cektin. kalan bakiye:", bakiye, "turk lirasi")

    elif secim == "3":
        print("Islem bitti.")
        break

    else:
        print("Gecersiz secim! 1 ile 3 arasinda bir deger girin.")
