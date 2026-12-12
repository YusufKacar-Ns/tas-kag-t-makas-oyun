import random


SECENEKLER = {"1": "taş", "2": "kâğıt", "3": "makas"}
HEDEF_SKOR = 3

# Her hamle, sözlükte karşısında yazan hamleyi yener.
KURALLAR = {"taş": "makas", "kâğıt": "taş", "makas": "kâğıt"}


def tur_sonucu(oyuncu, bilgisayar):
    """İki hamleye bakarak turun sonucunu döndürür."""
    if oyuncu == bilgisayar:
        return "berabere"
    if KURALLAR[oyuncu] == bilgisayar:
        return "oyuncu"
    return "bilgisayar"


def oyna():
    oyuncu_puani = 0
    bilgisayar_puani = 0
    hamleler = list(SECENEKLER.values())

    print("Taş Kâğıt Makas")
    print(f"İlk {HEDEF_SKOR} galibiyete ulaşan oyunu kazanır.")

    while oyuncu_puani < HEDEF_SKOR and bilgisayar_puani < HEDEF_SKOR:
        secim = input("\n1) Taş  2) Kâğıt  3) Makas  0) Çıkış > ").strip()
        if secim == "0":
            print("Oyun sonlandırıldı.")
            return
        if secim not in SECENEKLER:
            print("Geçersiz seçim. 1, 2, 3 veya 0 gir.")
            continue

        oyuncu = SECENEKLER[secim]
        bilgisayar = random.choice(hamleler)
        print(f"Sen {oyuncu} seçtin. Bilgisayar {bilgisayar} seçti.")

        sonuc = tur_sonucu(oyuncu, bilgisayar)
        if sonuc == "oyuncu":
            oyuncu_puani += 1
            print("Bu turu sen kazandın.")
        elif sonuc == "bilgisayar":
            bilgisayar_puani += 1
            print("Bu turu bilgisayar kazandı.")
        else:
            print("Bu tur berabere.")

        print(f"Skor | Sen {oyuncu_puani} | Bilgisayar {bilgisayar_puani}")

    if oyuncu_puani == HEDEF_SKOR:
        print("\nOyunu sen kazandın!")
    else:
        print("\nOyunu bilgisayar kazandı.")


if __name__ == "__main__":
    try:
        oyna()
    except (EOFError, KeyboardInterrupt):
        print("\nOyun sonlandırıldı.")
