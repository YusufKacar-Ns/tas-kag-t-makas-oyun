"""Düello ekranı, rakiplerin kişilikleri ve tur geri bildirimi."""

from math import sin

import pygame

from cizim import (
    AK,
    ALTIN,
    BAKIR,
    GECE,
    GUMUS,
    HAMLE_ADI,
    ISARET,
    KOR,
    PARLAK,
    YESIM,
    baklava,
    cerceve,
    dugme,
    golgelik,
    gosterge,
    isik,
    koy,
    portre,
    yaz,
)
from kurallar import ADLAR, CAN, HAMLELER, RAKIPLER
from sahne import IZLER, VURUS, carpma, eller
from simgeler import simge

TAKTIKLER = (
    ("Her tur rastgele seçer.", "Düzen aramak seni yanıltır."),
    ("Son altı hamlende en sık", "kullandığını kolluyor."),
    ("Son hamleni hangi hamlenin", "izlediğini öğrenir."),
    ("Dört tahmini yarıştırır.", "En isabetlisine güvenir."),
)
SOZLER = (
    ("İlk taşı kim atacak bakalım?", "Bir daha, bir daha!", "Şans benim cebimde!", "Aklımı mı okudun?"),
    (
        "Ne kadar sık tekrarlarsan o kadar net görürüm.",
        "Hesabımda bu yoktu.",
        "Yine aynı iz.",
        "İkimiz de bekledik.",
    ),
    (
        "Önce adımını, sonra niyetini bilirim.",
        "Savunmamı deldin.",
        "Sıradaki adımını da biliyorum.",
        "Kılıçlar kilitlendi.",
    ),
    (
        "Bir gölge, sahibinden çok şey anlatır.",
        "Gölgeni aştın.",
        "Bunu daha önce görmüştüm.",
        "Dengeyi bulduk.",
    ),
)
NEDEN = {"Taş": "Taş makası kırar.", "Kâğıt": "Kâğıt taşı sarar.", "Makas": "Makas kâğıdı keser."}


def skor(ekran, oyun):
    """İki portreyi, puanları, hedefi ve tur sayısını tek şeritte toplar."""
    m = oyun.mac
    for i, puan in enumerate((m.oyuncu_puani, m.rakip_puani)):
        yon = 1 if i else -1
        renk = KOR if i else YESIM
        x = 640 + yon * 390
        pygame.draw.circle(ekran, GECE, (x, 66), 47)
        pygame.draw.circle(ekran, ALTIN, (x, 66), 43, 2)
        koy(ekran, portre(oyun.sira if i else -1, 78), x, 66)
        ad = ADLAR[oyun.sira] if i else "Sen"
        yaz(ekran, ad, 640 + yon * 232, 45, 27, AK, "baslik", golge=2, en=193)
        if m.yildirim and i:
            yaz(ekran, RAKIPLER[oyun.sira], 872, 86, 21, KOR)
            continue
        sayi = CAN - m.rakip_puani if m.yildirim else puan
        vurdu = oyun.evre == "ac" and m.turlar[-1][2] == -yon
        boy = 66
        merkez = 640 if m.yildirim else 640 + yon * 71
        if vurdu and oyun.sure < 0.42 and oyun.kayit["hareket"]:
            boy += round(17 * sin(oyun.sure / 0.42 * 3.14))
            isik(ekran, merkez, 66, 162, 127, (68, 47, 17))
        if m.yildirim:
            yaz(ekran, "PUAN", 640, 27, 16, ALTIN, aralik=3, golge=2)
        yaz(
            ekran,
            puan,
            merkez,
            75 if m.yildirim else 66,
            boy,
            renk if vurdu else AK,
            "baslik",
            golge=3,
            en=142 if m.yildirim else 98,
        )
        hedef = CAN if m.yildirim else m.hedef
        for j in range(hedef):
            x = 640 + yon * 232 + int((j - (hedef - 1) / 2) * 37)
            baklava(ekran, x, 85, 11, GECE)
            baklava(ekran, x, 85, 11, renk, 1)
            if j < sayi:
                baklava(ekran, x, 85, 7, renk)
                isik(ekran, x, 85, 49, 46, (44, 37, 11))
    if not m.yildirim:
        baklava(ekran, 640, 65, 9, ALTIN, 1)
        baklava(ekran, 640, 65, 4, PARLAK)
    tur = len(m.turlar) + int(oyun.evre != "ac")
    baslik = f"TUR  {tur:02d}"
    if m.yildirim:
        baslik += f"     •     KALAN CANIN   {CAN - m.rakip_puani}"
    if oyun.mod == "turnuva":
        baslik = f"DÜELLO  {oyun.sira + 1}/4     •     " + baslik
    if oyun.kritik() and not m.yildirim:
        baslik = "MAÇ PUANI     •     " + baslik
    yaz(ekran, baslik, 640, 133, 19, PARLAK, "kalin", aralik=2, golge=2, en=425)
    oyun.koseler.append(("geri", pygame.Rect(34, 34, 122, 52)))
    renk = PARLAK if oyun.uzerinde == "geri" else AK
    koy(ekran, simge("mola", 29, renk), 60, 60)
    yaz(ekran, "Mola", 83, 60, 20, renk, "kalin", "sol", golge=2)
    if m.yildirim:
        yaz(ekran, "YILDIRIM", 1170, 60, 18, PARLAK, aralik=2, golge=2)
    else:
        yaz(ekran, f"İLK {m.hedef} PUAN", 1170, 60, 18, PARLAK, aralik=2, golge=2)


def secim(ekran, oyun):
    """Hamle düğmelerini, rakibin tepkisini ve varsa geri sayımı gösterir."""
    m = oyun.mac
    if m.yildirim:
        kalan = max(0, m.sure_siniri() - oyun.sure)
        renk = PARLAK if kalan >= 2 else KOR
        yaz(ekran, f"{kalan:.1f}".replace(".", ","), 640, 246, 48, renk, "baslik", golge=2)
        gosterge(ekran, 521, 481, 238, kalan / m.sure_siniri(), renk)
    else:
        koy(ekran, simge("kilic", 76, PARLAK), 640, 247)
    y = 527 if m.yildirim else 508
    cerceve(ekran, (492, y - 25, 296, 50), BAKIR, GECE, 19)
    for x in (492, 788):
        baklava(ekran, x, y, 6, ALTIN)
    yaz(ekran, "Hamleni Seç", 640, y, 32, PARLAK, "baslik", golge=3)
    for i, ad in enumerate(HAMLE_ADI):
        dugme(ekran, oyun, str(i), (151 + 331 * i, 564, 316, 74), ad, ISARET[i], str(i + 1), 26)
    tepki = 0
    if m.turlar and m.kararlar[-1][0] == m.rakip:
        tepki = {1: 1, -1: 2, 0: 3}[m.turlar[-1][2]]
    soz = SOZLER[oyun.sira][tepki]
    yaz(ekran, f"{ADLAR[oyun.sira]}   “{soz}”", 640, 681, 21, GUMUS, "duz", golge=2)


def sonuc(ekran, oyun):
    """Turun nasıl kazanıldığını ve seriyi hamlelerle birlikte açıklar."""
    oyuncu, rakip, sonuc = oyun.mac.turlar[-1]
    renk = {1: IZLER[oyun.kayit["iz"]], 0: PARLAK, -1: KOR}[sonuc]
    mesaj = {1: "Tur Senin", 0: "Berabere", -1: "Tur Rakibin"}[sonuc]
    if oyuncu is None:
        mesaj = "Süre Doldu"
    ekran.blit(golgelik(1280, 293, 0, 225), (0, 427))
    for i, hamle in enumerate((oyuncu, rakip)):
        x = 1007 if i else 273
        c = KOR if i else YESIM
        if hamle:
            koy(ekran, simge(ISARET[HAMLELER.index(hamle)], 40, c), x, 530)
        yaz(ekran, hamle or "Seçim yok", x, 579, 27, c, "baslik", golge=3)
    yaz(ekran, mesaj, 640, 537, 49, renk, "baslik", golge=4)
    bilgi = NEDEN[oyuncu if sonuc == 1 else rakip] if sonuc else "Aynı hamle. Puan değişmedi."
    if oyuncu is None:
        bilgi = "Hamle yapamadın. Bir can kaybettin."
    elif oyun.mac.seri > 1:
        bilgi += f"   •   {oyun.mac.seri} tur üst üste!"
    yaz(ekran, bilgi, 640, 604, 24, AK, "duz", golge=2)
    yaz(ekran, "Tıkla veya boşluğa basarak geç", 640, 675, 18, GUMUS, "duz")


def mac_ekrani(ekran, oyun):
    """Ritme uygun olarak seçimi, sayımı ve darbeyi sahneye taşır."""
    eller(ekran, oyun)
    if oyun.evre == "sec":
        secim(ekran, oyun)
    elif oyun.evre == "say":
        sayi = max(1, 3 - int(oyun.sure / VURUS))
        yaz(ekran, sayi, 640, 247, 71, PARLAK, "baslik", golge=3)
        yaz(ekran, "SEÇİMİN", 640, 529, 19, AK, aralik=4, golge=2)
        yaz(ekran, oyun.hamle, 640, 590, 48, "varak", "baslik", golge=3)
    else:
        carpma(ekran, oyun)
        sonuc(ekran, oyun)
    skor(ekran, oyun)
