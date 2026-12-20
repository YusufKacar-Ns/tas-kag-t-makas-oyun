"""Ekran açmadan da oynanabilen düello, tahminler ve süreli oyun."""

import random

HAMLELER = ("Taş", "Kâğıt", "Makas")
YENER = {"Taş": "Makas", "Kâğıt": "Taş", "Makas": "Kâğıt"}
RAKIPLER = ("Acemi", "Analist", "Usta", "Bilge")
ADLAR = ("Kıvılcım", "Kuzgun", "Kızıl Han", "Günhan")
HEDEF = 3
CAN = 3


def tur_sonucu(oyuncu, bilgisayar):
    """Galibiyette 1, beraberlikte 0, yenilgide -1 döndürür."""
    if oyuncu == bilgisayar:
        return 0
    if YENER[oyuncu] == bilgisayar:
        return 1
    return -1


def cevap_bul(tahmin):
    """Tahmin edilen hamleyi yenen seçeneği bulur."""
    for hamle in HAMLELER:
        if YENER[hamle] == tahmin:
            return hamle


def takip_edenler(gecmis, uzunluk):
    """Sondaki dizinin önceki örneklerinden hemen sonra ne geldiğini bulur."""
    dizi = gecmis[-uzunluk:]
    return [gecmis[i] for i in range(uzunluk, len(gecmis)) if gecmis[i - uzunluk : i] == dizi]


def en_sik(adaylar):
    """Eşit sıklıktaki en güçlü adaylardan birini kura ile seçer."""
    sayi = max(adaylar.count(h) for h in HAMLELER)
    return random.choice([h for h in HAMLELER if adaylar.count(h) == sayi])


def bilge_tahmini(gecmis):
    """Dört tahminin geçmişteki isabetlerine göre bugünkü oylarını tartar."""
    gecmis = gecmis[-18:]

    def oneriler(dizi):
        """Tekrarı, favoriyi, tekli ve ikili dizileri ayrı ayrı sınar."""
        return [[dizi[-1]], dizi[-6:], takip_edenler(dizi, 1), takip_edenler(dizi, 2)]

    guven = [1, 1, 2, 3]
    for i in range(2, len(gecmis)):
        for sira, adaylar in enumerate(oneriler(gecmis[:i])):
            if adaylar:
                oran = adaylar.count(gecmis[i]) / len(adaylar)
                guven[sira] = max(0.25, guven[sira] + 3 * oran - 1)
    oy = {h: 0 for h in HAMLELER}
    for agirlik, adaylar in zip(guven, oneriler(gecmis)):
        if adaylar:
            for h in adaylar:
                oy[h] += agirlik / len(adaylar)
    return random.choice([h for h in HAMLELER if oy[h] == max(oy.values())])


def tahmin_et(rakip, gecmis):
    """Yalnızca tamamlanmış hamlelere bakarak rakibin tahminini üretir."""
    if rakip == "Acemi" or len(gecmis) < 2:
        return None
    if rakip == "Bilge":
        return bilge_tahmini(gecmis)
    if rakip == "Usta":
        adaylar = takip_edenler(gecmis[-18:], 1)
        if adaylar:
            return en_sik(adaylar)
    return en_sik(gecmis[-6:])


def karar_ver(rakip, gecmis):
    """Tahmine güvenmezse rastgele, güvenirse karşı hamle oynar."""
    tahmin = tahmin_et(rakip, gecmis)
    olasilik = {"Acemi": 0, "Analist": 0.65, "Usta": 0.85, "Bilge": 0.94}
    if tahmin is not None and random.random() < olasilik[rakip]:
        return cevap_bul(tahmin), tahmin, True
    return random.choice(HAMLELER), tahmin, False


def hamle_sec(rakip, gecmis):
    """Kararın açıklamasına gerek yoksa yalnızca seçilen hamleyi verir."""
    return karar_ver(rakip, gecmis)[0]


class Mac:
    """Bir düellonun veya üç canlı Yıldırım koşusunun bütün kuralları."""

    def __init__(self, rakip, hedef=HEDEF, yildirim=False):
        """Sıfır puanla başlar ve ilk rakip hamlesini hemen kilitler."""
        if rakip not in RAKIPLER or hedef not in (1, 3, 5):
            raise ValueError("Geçersiz rakip veya hedef.")
        self.yildirim = yildirim
        self.rakip = RAKIPLER[0] if yildirim else rakip
        self.hedef = hedef
        self.oyuncu_puani = 0
        self.rakip_puani = 0
        self.seri = 0
        self.en_iyi_seri = 0
        self.turlar = []
        self.gecmis = []
        self.kararlar = []
        self.hazirla()

    def hazirla(self):
        """Oyuncu seçim yapmadan önce hem hamleyi hem gerekçesini saklar."""
        self.bilgisayar, self.tahmin, self.kullandi = karar_ver(self.rakip, self.gecmis[-18:])

    def bitti(self):
        """Düelloda hedefi, Yıldırım'da kalan canları kontrol eder."""
        if self.yildirim:
            return self.rakip_puani >= CAN
        return max(self.oyuncu_puani, self.rakip_puani) >= self.hedef

    def sure_siniri(self):
        """Yıldırım'da puan arttıkça seçim süresini 1,6 saniyeye kadar kısaltır."""
        return max(1.6, 5 - self.oyuncu_puani * 0.32) if self.yildirim else None

    def sure_doldu(self):
        """Yalnızca süreli oyunda seçimsiz geçen turu kayıp sayar."""
        if self.yildirim and not self.bitti():
            return self.turu_isle(None, -1)

    def oyna(self, oyuncu):
        """Geçerli hamleyi önceden saklanan bilgisayar hamlesiyle kıyaslar."""
        if self.bitti() or oyuncu not in HAMLELER:
            return None
        self.gecmis.append(oyuncu)
        return self.turu_isle(oyuncu, tur_sonucu(oyuncu, self.bilgisayar))

    def turu_isle(self, oyuncu, sonuc):
        """Skoru, seriyi ve sonraki rakibin önceden seçilen hamlesini günceller."""
        self.turlar.append((oyuncu, self.bilgisayar, sonuc))
        self.kararlar.append((self.rakip, self.tahmin, self.kullandi))
        if sonuc == 1:
            self.oyuncu_puani += 1
            self.seri += 1
            self.en_iyi_seri = max(self.en_iyi_seri, self.seri)
        else:
            self.seri = 0
            if sonuc == -1:
                self.rakip_puani += 1
        if not self.bitti():
            if self.yildirim:
                self.rakip = RAKIPLER[min(3, self.oyuncu_puani // 3)]
            self.hazirla()
        return sonuc
