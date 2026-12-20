"""Menüler, rakip seçimi, alıştırma, profil ve maç sonu."""

from math import cos, pi, sin

import pygame

from cizim import (
    AK,
    ALTIN,
    BAKIR,
    CIZGI,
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
    geri_tusu,
    golgelik,
    gosterge,
    isik,
    koy,
    perde,
    portre,
    serit,
    tus,
    ust_baslik,
    yaz,
    yumusat,
)
from duello import SOZLER, TAKTIKLER, mac_ekrani
from ilerleme import BASARIMLAR, ESIKLER, UNVANLAR, iz_siniri, rutbe
from kurallar import ADLAR, HAMLELER, RAKIPLER
from sahne import DONMA, arka_plan, eli_koy, kutla
from simgeler import simge


def gunes_muhru(ekran, x, y, boy, zaman):
    """Güneş mührünün çevresinde yavaşça dönen altın uçları çizer."""
    r = boy / 2
    isik(ekran, x, y, boy * 2, boy * 2, (47, 29, 7))
    for i in range(32):
        a = i * pi / 16 + zaman * 0.1
        d = r * (0.85 if i % 2 else 1)
        pygame.draw.aaline(
            ekran,
            BAKIR if i % 2 else ALTIN,
            (x + r * 0.72 * cos(a), y + r * 0.72 * sin(a)),
            (x + d * cos(a), y + d * sin(a)),
        )
    pygame.draw.circle(ekran, PARLAK, (x, y), round(r * 0.68), 1)
    koy(ekran, simge("muhur", round(0.99 * boy), ALTIN), x, y)


def unvan(ekran, veri, x, y):
    """Rütbeyi ve bir sonraki eşiğe kalan deneyimi gösterir."""
    xp = veri["xp"]
    sira = rutbe(xp)
    son = sira == len(ESIKLER) - 1
    hedef = ESIKLER[sira if son else sira + 1]
    oran = 1 if son else (xp - ESIKLER[sira]) / (hedef - ESIKLER[sira])
    baklava(ekran, x, y, 25, GECE)
    baklava(ekran, x, y, 25, ALTIN, 1)
    baklava(ekran, x, y, 21, BAKIR, 1)
    yaz(ekran, sira + 1, x, y, 22, PARLAK, "baslik")
    yaz(ekran, UNVANLAR[sira], x + 39, y - 9, 22, AK, "kalin", "sol", golge=2)
    metin = f"{xp} XP" if son else f"{xp} / {hedef} XP"
    yaz(ekran, metin, x + 287, y - 9, 17, ALTIN, "kalin", "sag", golge=2, en=125)
    gosterge(ekran, x + 39, y + 11, 248, oran)


def ana_menu(ekran, oyun):
    """Kapak üzerinde beş seçenek ve iki kısa yol gösterir."""
    arka_plan(ekran, oyun, True)
    t = oyun.zaman if oyun.kayit["hareket"] else 0
    merkez = 310
    gunes_muhru(ekran, merkez, 74, 84, t)
    for yon in (-1, 1):
        pygame.draw.aaline(ekran, BAKIR, (merkez + yon * 55, 74), (merkez + yon * 148, 74))
        baklava(ekran, merkez + yon * 62, 74, 3, ALTIN)
    yaz(ekran, "TUTULMA", merkez, 165, 89, "varak", "baslik", aralik=1, golge=5, en=515)
    yaz(ekran, "TAŞ KÂĞIT MAKAS", merkez, 230, 23, PARLAK, "kalin", aralik=6, golge=2)
    if t:
        isik(ekran, 176 + int(101 * sin(0.79 * t)), 139, 126, 28, (53, 43, 21))
    secenekler = (
        ("hizli", "Hızlı Maç", "kilic"),
        ("turnuva", "Turnuva", "kupa"),
        ("yildirim", "Yıldırım", "simsek"),
        ("profil", "Ustalık", "muhur"),
        ("ayar", "Ayarlar", "ayar"),
    )
    for i, (kod, ad, sim) in enumerate(secenekler):
        y = 311 + 63 * i
        a = pygame.Rect(89, y - 29, 420, 58)
        oyun.tuslar.append((kod, a))
        secili = kod == oyun.odak
        if secili:
            isik(ekran, merkez - 14, y, 526, 102, (26, 57, 49))
            for yon in (-1, 1):
                pygame.draw.aaline(ekran, BAKIR, (101, y + yon * 29), (497, y + yon * 29))
                pygame.draw.aaline(ekran, ALTIN, (102, y + yon * 29), (225, y + yon * 29))
            for x in (101, 497):
                baklava(ekran, x, y, 12, ALTIN, 1)
                baklava(ekran, x, y, 5, PARLAK)
            renk = PARLAK
            isik(ekran, 101, y, 73 + round(12 * sin(t * 3)), 57, (63, 43, 12))
        else:
            renk = (226, 227, 213)
        koy(ekran, simge(sim, 31, ALTIN if secili else (190, 163, 114)), 161, y)
        yaz(ekran, ad, 209, y, 30, renk, "baslik", "sol", aralik=1, golge=2)
        if kod == "turnuva" and oyun.kayit["asama"]:
            yaz(ekran, str(oyun.kayit["asama"] + 1) + "/4", 451, y, 20, ALTIN)
    oyun.koseler.extend(
        [
            ("kural", pygame.Rect(78, 644, 225, 53)),
            ("geri", pygame.Rect(325, 644, 145, 53)),
            ("profil", pygame.Rect(916, 621, 327, 79)),
        ]
    )
    for x, kod, kisa, ad in [(106, "kural", "F1", "Nasıl oynanır?"), (353, "geri", "ESC", "Çıkış")]:
        renk = PARLAK if oyun.uzerinde == kod else GUMUS
        tus(ekran, kisa, x, 670, renk)
        yaz(ekran, ad, x + 31, 670, 20, renk, "duz", "sol", golge=2)
    unvan(ekran, oyun.kayit, 935, 662)


def rakipler(ekran, oyun):
    """Serbest seçimde taktikleri, turnuvada tamamlanan durakları gösterir."""
    yol = oyun.sayfa == "yol"
    asama = oyun.kayit["asama"]
    ust_baslik(ekran, "TURNUVA" if yol else "HIZLI MAÇ", "Dört Maskenin Yolu" if yol else "Rakibini Seç")
    for i, ad in enumerate(ADLAR):
        x = 189 + i * 301
        secili = i == asama if yol else str(i) == oyun.odak
        y = 193 if secili else 203
        alan = pygame.Rect(x - 139, y, 278, 363)
        if not yol:
            oyun.tuslar.append((str(i), alan))
        if secili:
            isik(ekran, x, y + 173, 446, 486, (76, 47, 14))
        cerceve(ekran, alan, ALTIN if secili else CIZGI, GECE)
        ekran.blit(portre(i, 258, False), (x - 129, y + 10))
        ekran.blit(golgelik(258, 116, 0, 255), (x - 129, y + 152))
        if yol and i != asama:
            ekran.blit(golgelik(258, 258, 140, 157), (x - 129, y + 10))
        if secili:
            cerceve(ekran, alan.inflate(-8, -8), BAKIR, kes=6)
            baklava(ekran, x, y, 8, PARLAK)
        baklava(ekran, x - 103, y + 35, 20, GECE)
        baklava(ekran, x - 103, y + 35, 20, ALTIN, 1)
        if yol and i < asama:
            koy(ekran, simge("onay", 22, YESIM), x - 103, y + 35)
        else:
            yaz(ekran, i + 1, x - 103, y + 35, 20, PARLAK, "dar")
        kazanilan = oyun.kayit["yenilen"][i]
        if kazanilan and not yol:
            cerceve(ekran, (x + 48, y + 21, 72, 29), BAKIR, GECE, 4)
            koy(ekran, simge("kilic", 19, ALTIN), x + 64, y + 35)
            yaz(ekran, kazanilan, x + 94, y + 35, 18, AK, "dar", en=37)
        yaz(ekran, ad, x, y + 234, 29, AK, "baslik", golge=2)
        yaz(ekran, RAKIPLER[i], x, y + 268, 20, ALTIN, "kalin", aralik=2)
        for j, satir in enumerate(TAKTIKLER[i]):
            yaz(ekran, satir, x, y + 305 + 24 * j, 19, GUMUS, "duz", en=246)
    if yol:
        ad = "Yola Çık" if not asama else "Devam Et"
        dugme(ekran, oyun, "basla", (824, 606, 333, 66), ad, "kilic", boy=25)
        yaz(ekran, f"{asama + 1}. düello   /   {ADLAR[asama]}", 111, 619, 24, ALTIN, "baslik", "sol")
        yaz(
            ekran,
            "3 puana ulaş. Yenilirsen aynı duraktan yeniden başlayabilirsin.",
            111,
            657,
            21,
            AK,
            "duz",
            "sol",
        )
    else:
        yaz(ekran, "“" + SOZLER[int(oyun.odak)][0] + "”", 640, 613, 24, PARLAK, "duz")
        yaz(
            ekran,
            f"{oyun.kayit['hedef']} puana ulaşan kazanır     •     1 – 4   Rakip seç     •     Enter   Başla",
            640,
            669,
            19,
            GUMUS,
        )


def firtina(ekran, oyun):
    """Yıldırım koşusunun risklerini ve rekoru açıklar."""
    ust_baslik(ekran, "YILDIRIM", "Son Cana Kadar")
    isik(ekran, 640, 268, 500, 313, (83, 48, 13))
    koy(ekran, simge("simsek", 123, ALTIN), 640, 264)
    for i in (-1, 0, 1):
        baklava(ekran, 640 + i * 36, 367, 11, KOR)
    yaz(ekran, "Üç canın var. Her galibiyet bir puan.", 640, 421, 29)
    yaz(
        ekran,
        "Kaybedersen veya süren dolarsa bir can gider. Beraberlikte canın korunur.",
        640,
        465,
        22,
        GUMUS,
        "duz",
    )
    yaz(
        ekran,
        "Her üç puanda daha güçlü bir maskeyle karşılaşırsın. Süren 5 saniyeden 1,6’ya iner.",
        640,
        498,
        22,
        GUMUS,
        "duz",
    )
    yaz(
        ekran,
        f"En iyi skorun   {oyun.kayit['rekor']}     •     Toplam koşu   {oyun.kayit['kosu']}",
        640,
        556,
        23,
        ALTIN,
    )
    dugme(ekran, oyun, "basla", (475, 606, 330, 65), "Başla", "simsek", boy=25)


def kurallar(ekran, oyun):
    """Bir örnek hamleyi yenmeyi puansız olarak denetir."""
    ust_baslik(ekran, "ALIŞTIRMA", "Nasıl Oynanır?")
    for i, bilgi in enumerate(("Makası kırar", "Taşı sarar", "Kâğıdı keser")):
        x = 258 + i * 382
        ekran.set_clip((x - 168, 172, 336, 157))
        eli_koy(ekran, False, i, 6 if i else 0, x + 149, 256, 5, 0.51 if i else 0.62)
        ekran.set_clip(None)
        yaz(ekran, bilgi, x, 342, 22, GUMUS)
        dugme(ekran, oyun, str(i), (x - 151, 376, 302, 64), HAMLE_ADI[i], ISARET[i], str(i + 1), 23)
    s = oyun.ders_sonucu
    bilgi = {
        None: "Yukarıdaki düğmelerden birini dene.",
        1: "Doğru! Şimdi yeni eli yen.",
        0: "Berabere. Başka bir hamle dene.",
        -1: "Rakip kazandı. Tekrar dene.",
    }
    yaz(ekran, f"Rakibin hamlesi   /   {HAMLELER[oyun.ornek]}", 640, 499, 27, PARLAK)
    yaz(ekran, bilgi[s], 640, 540, 22, YESIM if s == 1 else AK)
    serit(ekran, 640, 578, 533)
    yaz(
        ekran,
        "Kazanan 1 puan alır. Aynı hamlede skor değişmez. Rakip senden önce seçer.",
        640,
        617,
        21,
        GUMUS,
        "duz",
    )
    yaz(
        ekran,
        "1 – 3   Hamle      •      Esc   Geri veya mola      •      M   Müzik      •      S   Efektler      •      F11   Tam ekran",
        640,
        672,
        19,
        GUMUS,
    )


def profil(ekran, oyun):
    """Profil, rekorlar ve sekiz mührün açılma koşullarını sıralar."""
    v = oyun.kayit
    ust_baslik(ekran, "USTALIK", "Başarımlar")
    unvan(ekran, v, 127, 210)
    istatistik = [
        ("Düello", v["mac"]),
        ("Galibiyet", v["galibiyet"]),
        ("Kupa", v["kupa"]),
        ("En iyi seri", v["seri"]),
        ("Yıldırım", v["rekor"]),
    ]
    for i, (ad, deger) in enumerate(istatistik):
        x = 548 + 144 * i
        yaz(ekran, deger, x, 197, 30, PARLAK, "baslik", en=118)
        yaz(ekran, ad, x, 232, 18, GUMUS)
    for i, (ad, aciklama, sim) in enumerate(BASARIMLAR):
        x, y = 85 + i % 2 * 565, 271 + i // 2 * 77
        alindi = i in v["basarim"]
        renk = ALTIN if alindi else GUMUS
        cerceve(ekran, (x, y, 546, 68), BAKIR if alindi else CIZGI, GECE)
        koy(ekran, simge(sim, 39, renk if alindi else (119, 131, 130)), x + 41, y + 34)
        yaz(ekran, ad, x + 83, y + 21, 21, renk, "kalin", "sol")
        yaz(ekran, aciklama, x + 83, y + 46, 18, GUMUS, "duz", "sol", en=409)
        koy(ekran, simge("onay" if alindi else "kilit", 23, renk), x + 513, y + 34)
    yazi = f"{len(v['basarim'])} / 8 mühür   •   2 ve 4 mühürde yeni ışık renkleri açılır."
    yaz(ekran, yazi, 640, 603, 19, ALTIN)
    dugme(ekran, oyun, "ana", (513, 641, 254, 54), "Ana Menü")


def ayarlar(ekran, oyun):
    """Kalıcı tercihleri ve açık görsel ödülleri gösterir."""
    ust_baslik(ekran, "SEÇENEKLER", "Ayarlar")
    veri = oyun.kayit
    satirlar = (
        ("muzik_duzeyi", "Müzik"),
        ("ses_duzeyi", "Ses efektleri"),
        ("hedef", "Hızlı maç hedefi"),
        ("hizli", "Hızlı animasyon"),
        ("hareket", "Hareket ve parçacıklar"),
        ("sarsinti", "Ekran sarsıntısı"),
        ("tam", "Tam ekran"),
        ("iz", "Vuruş ışığı"),
    )
    for i, (ad, metin) in enumerate(satirlar):
        y = 203 + 57 * i
        a = pygame.Rect(244, y - 25, 792, 51)
        oyun.tuslar.append((ad, a))
        secili = ad == oyun.odak
        renk = PARLAK if secili else AK
        cerceve(ekran, a, ALTIN if secili else CIZGI, (16, 48, 50) if secili else GECE, 6)
        yaz(ekran, metin, 278, y, 21, renk, "kalin", "sol")
        if ad.endswith("duzeyi"):
            acik = veri[ad.split("_")[0]]
            deger = "%" + str(veri[ad]) if acik else "Kapalı"
            gosterge(ekran, 584, y - 2, 119, veri[ad] / 100 if acik else 0)
        elif ad == "hedef":
            deger = str(veri[ad]) + " puan"
        elif ad == "iz":
            deger = ("Yeşim", "Safir", "Ametist")[veri[ad]]
        else:
            deger = "Açık" if veri[ad] else "Kapalı"
        yaz(ekran, deger, 862, y, 21, renk)
        for x, isaret in ((735, "‹"), (989, "›")):
            yaz(ekran, isaret, x, y, 32, ALTIN)
    bilgi = {
        "iz": f"{iz_siniri(veri) + 1} / 3 renk açık. Yeni renkler için başarım topla.",
        "hareket": "Kapatınca parçacıklar, sarsıntı ve hızlı kamera hareketleri durur.",
        "hedef": "Hedef sonraki hızlı maçtan itibaren geçerli.",
        "hizli": "Sayımı ve sonucu hızlandırır. Karar süren değişmez.",
    }
    yazi = bilgi.get(
        oyun.odak, "Değiştirmek için yön tuşlarını veya satırın iki yanındaki okları kullan."
    )
    if not oyun.sesler.hazir:
        yazi = "Ses aygıtı bulunamadı. Oyun sessiz çalışıyor."
    yaz(ekran, yazi, 640, 670, 20, GUMUS, "duz")


def mola(ekran, oyun):
    """Maçın son karesinin üzerinde mola menüsünü açar."""
    yaz(ekran, "Mola", 640, 185, 64, "varak", "baslik")
    yaz(ekran, "Ana menüye dönersen bu karşılaşma sayılmaz.", 640, 263, 22, GUMUS)
    for i, (kod, ad, sim) in enumerate(
        [("devam", "Devam Et", "ileri"), ("ayar", "Ayarlar", "ayar"), ("ana", "Ana Menü", "geri")]
    ):
        dugme(ekran, oyun, kod, (450, 319 + i * 84, 380, 65), ad, sim)


def cikis(ekran, oyun):
    """Yanlışlıkla çıkışa karşı son bir seçim sunar."""
    yaz(ekran, "Oyundan çıkılsın mı?", 640, 290, 48, "varak", "baslik")
    dugme(ekran, oyun, "vazgec", (348, 397, 282, 63), "Vazgeç")
    dugme(ekran, oyun, "cik", (650, 397, 282, 63), "Çıkış")


def son_turlar(ekran, mac):
    """Son altı turu simge ve karşılaştırma işaretiyle özetler."""
    son = mac.turlar[-6:]
    for i, (sen, o, sonuc) in enumerate(son):
        x = 640 + int((i - (len(son) - 1) / 2) * 157)
        renk = {1: YESIM, 0: ALTIN, -1: KOR}[sonuc]
        cerceve(ekran, (x - 73, 331, 146, 88), BAKIR, GECE, 7)
        yaz(ekran, f"TUR  {len(mac.turlar) - len(son) + i + 1}", x, 352, 16, GUMUS, "dar", aralik=2)
        for j, hamle in enumerate((sen, o)):
            if hamle:
                koy(
                    ekran,
                    simge(ISARET[HAMLELER.index(hamle)], 32, KOR if j else YESIM),
                    x - 36 + j * 72,
                    388,
                )
            else:
                yaz(ekran, "–", x - 36, 388, 24, GUMUS)
        yaz(ekran, {1: ">", -1: "<", 0: "="}[sonuc], x, 388, 21, renk)
        pygame.draw.line(ekran, renk, (x - 47, 417), (x + 47, 417), 2)


def sampiyon(ekran, oyun, t):
    """Dört rakibi de yenen oyuncuya özel kupa tablosunu açar."""
    m = oyun.mac
    odul = m.odul
    xp = oyun.kayit["xp"]
    if t < 3.95:
        kutla(ekran, t, True)
    yaz(ekran, "DÖRT MASKENİN YOLU", 331, 76, 19, PARLAK, aralik=4)
    yaz(ekran, "Şampiyon", 330, 159, 76, "varak", "baslik", golge=4)
    serit(ekran, 330, 219, 418)
    for i in range(4):
        x = 156 + i * 117
        pygame.draw.circle(ekran, ALTIN, (x, 288), 44, 2)
        koy(ekran, portre(i, 79), x, 288)
        baklava(ekran, x, 327, 14, GECE)
        baklava(ekran, x, 327, 14, ALTIN, 1)
        koy(ekran, simge("onay", 16, PARLAK), x, 327)
    yaz(
        ekran,
        f"Final   •   {m.oyuncu_puani} – {m.rakip_puani}   •   {oyun.kayit['kupa']}. kupan",
        330,
        386,
        26,
        AK,
        "kalin",
        golge=2,
    )
    kazanc = round((xp - odul["onceki"]) * yumusat((t - 0.12) / 0.83))
    yaz(ekran, f"+{kazanc} XP   •   {UNVANLAR[rutbe(xp)]}", 330, 433, 27, PARLAK, "baslik", golge=2)
    acilan = [BASARIMLAR[i][0] for i in odul["yeni"]]
    bilgi = "Yeni mühürler" if acilan else "Dört maske de sana boyun eğdi."
    if odul["iz"]:
        bilgi += "   •   Yeni vuruş ışığı"
    yaz(ekran, bilgi, 330, 480, 19, ALTIN, golge=2)
    yaz(ekran, "   •   ".join(acilan), 330, 513, 20, AK, en=528, golge=2)
    dugme(ekran, oyun, "turnuva", (65, 561, 258, 62), "Yeni Turnuva", boy=22)
    dugme(ekran, oyun, "ana", (337, 561, 258, 62), "Ana Menü", boy=22)
    inceleme_tusu(ekran, oyun, 330, 667)


def inceleme_tusu(ekran, oyun, x, y):
    """Maç sonundan karar defterine geçiş düğmesini çizer."""
    alan = pygame.Rect(x - 146, y - 22, 292, 44)
    oyun.tuslar.append(("incele", alan))
    renk = PARLAK if oyun.odak == "incele" else GUMUS
    if oyun.odak == "incele":
        cerceve(ekran, alan, BAKIR, GECE)
    yaz(ekran, "Turları incele", x, y, 20, renk, "kalin", golge=2)


def inceleme(ekran, oyun):
    """Her turda bilgisayarın seçimden önce verdiği kararı görünür kılar."""
    m = oyun.mac
    i = oyun.inceleme
    oyuncu, bilgisayar, sonuc = m.turlar[i]
    tur, tahmin, kullandi = m.kararlar[i]
    ad = ADLAR[RAKIPLER.index(tur)]
    ust_baslik(ekran, f"TUR  {i + 1} / {len(m.turlar)}", "Rakip Nasıl Seçti?")
    for j, hamle in enumerate((oyuncu, bilgisayar)):
        x = 974 if j else 306
        renk = KOR if j else YESIM
        if hamle:
            sira = HAMLELER.index(hamle)
            eli_koy(ekran, bool(j), sira, 6 if sira else 0, 521, 266, 5, 0.67 if sira else 0.79)
        yaz(ekran, ad if j else "Sen", x, 403, 21, renk, golge=2)
        yaz(ekran, hamle or "Süre doldu", x, 439, 28, AK, "baslik", golge=3)
    yaz(ekran, {1: ">", 0: "=", -1: "<"}[sonuc], 640, 275, 65, PARLAK)
    if tahmin is None:
        gerekce = (
            "Kıvılcım her tur kura çeker."
            if tur == "Acemi"
            else "Tahmin için en az iki hamle gerekiyor."
        )
        karar = f"Rastgele seçtiği hamle {bilgisayar.lower()} oldu."
    else:
        gerekce = {
            "Analist": "Son altı seçimin arasında en sık oynananı aradı.",
            "Usta": "Son hamlenin ardından gelenlere, örnek yoksa sıklığa baktı.",
            "Bilge": "Tekrar, sıklık ve iki sıra tahminini isabetlerine göre tarttı.",
        }[tur]
        kaynak = "tahminini kullandı" if kullandi else "bu kez kura çekti"
        karar = f"{tahmin} bekledi, {kaynak} ve {bilgisayar.lower()} oynadı."
    yaz(ekran, gerekce, 640, 504, 21, GUMUS)
    yaz(ekran, karar, 640, 543, 23, PARLAK)
    dugme(ekran, oyun, "onceki", (338, 594, 292, 59), "Önceki Tur")
    dugme(ekran, oyun, "sonra", (650, 594, 292, 59), "Sonraki Tur")
    yaz(ekran, "Sol / sağ   Tur değiştir      •      Esc   Özete dön", 640, 687, 18, GUMUS)


def mac_sonu(ekran, oyun):
    """Maç özetini, deneyim kazancını ve yeni mühürleri duyurur."""
    m = oyun.mac
    odul = m.odul
    t = oyun.sayfa_sure if oyun.kayit["hareket"] and oyun.ilk_sonuc else 6
    if odul["kupa"]:
        sampiyon(ekran, oyun, t)
        return
    kutlama = odul["zafer"] or odul["rekor"]
    baslik = "Zafer" if kutlama else "Yenilgi"
    if m.yildirim:
        baslik = "Yeni Rekor" if odul["rekor"] else "Koşu Bitti"
    if kutlama:
        isik(ekran, 640, 123, 825, 433, (91, 55, 12))
        if t < 3.95:
            kutla(ekran, t, False)
        gunes_muhru(ekran, 640, 82, 117, t)
    else:
        koy(ekran, simge("ay", 84, KOR), 640, 84)
    yaz(ekran, baslik, 640, 188, 65, "varak" if kutlama else KOR, "baslik", golge=4)
    if m.yildirim:
        metin = f"{m.oyuncu_puani} puan   •   Rekorun {oyun.kayit['rekor']}"
        yaz(ekran, metin, 640, 260, 33, AK)
    else:
        yaz(ekran, "Sen", 522, 262, 27, YESIM, "baslik", "sag")
        yaz(ekran, f"{m.oyuncu_puani}  –  {m.rakip_puani}", 640, 260, 44, AK, "baslik")
        yaz(ekran, ADLAR[oyun.sira], 758, 262, 27, KOR, "baslik", "sol")
    yaz(ekran, f"{len(m.turlar)} tur    •    En iyi seri   {m.en_iyi_seri}", 640, 304, 19, GUMUS)
    son_turlar(ekran, m)
    onceki = odul["onceki"]
    xp = oyun.kayit["xp"]
    kazanc = xp - onceki
    deger = round(kazanc * yumusat((t - 0.12) / 0.83))
    yaz(ekran, f"+{deger} XP", 640, 462, 31, PARLAK, "baslik")
    yeni = [BASARIMLAR[i][0] for i in odul["yeni"]]
    if yeni:
        bilgi = "Yeni başarım   /   " + "   •   ".join(yeni)
    elif m.yildirim:
        bilgi = "Yıldırım’da her üç puanda rakip değişir."
    else:
        bilgi = " ".join(TAKTIKLER[oyun.sira])
    yaz(ekran, bilgi, 640, 509, 21, AK, en=1080)
    acilan = []
    if rutbe(xp) > rutbe(onceki):
        acilan.append("Yeni unvan    " + UNVANLAR[rutbe(xp)])
    if odul["iz"]:
        acilan.append("Ayarlarda yeni ışık rengi açıldı")
    if not acilan:
        acilan = [UNVANLAR[rutbe(xp)], f"Toplam {xp} XP"]
    yaz(ekran, "    •    ".join(acilan), 640, 548, 20, ALTIN)
    ad = "Tekrar Dene" if m.yildirim else "Rövanş"
    if oyun.sonraki == "turnuva":
        ad = "Sıradaki Maç"
    dugme(ekran, oyun, oyun.sonraki, (301, 588, 326, 64), ad, "ileri")
    dugme(ekran, oyun, "ana", (654, 588, 326, 64), "Ana Menü", "geri")
    inceleme_tusu(ekran, oyun, 640, 684)


SAYFALAR = {
    "incele": inceleme,
    "ana": ana_menu,
    "hizli": rakipler,
    "yol": rakipler,
    "firtina": firtina,
    "kural": kurallar,
    "ayar": ayarlar,
    "profil": profil,
    "mola": mola,
    "sonuc": mac_sonu,
    "mac": mac_ekrani,
    "cikis": cikis,
}


def ciz(ekran, oyun):
    """Geçişte önceki kareyi eritir ve yeni ekranın düğmelerini toplar."""
    oyun.tuslar.clear()
    oyun.koseler.clear()
    hareket = oyun.kayit["hareket"]
    sayfa = oyun.sayfa
    if oyun.degisti:
        oyun.eski = ekran.copy() if hareket and oyun.zaman > 0 else None
        if sayfa == "mola" and oyun.donuk is None:
            oyun.donuk = ekran.copy()
        if sayfa == "mac":
            oyun.donuk = None
        oyun.degisti = False
    if sayfa == "mola" and oyun.donuk is not None:
        ekran.blit(oyun.donuk, (0, 0))
        perde(ekran, 203)
    elif sayfa != "ana":
        arka_plan(ekran, oyun)
        if sayfa == "sonuc":
            if not oyun.mac.odul["kupa"]:
                perde(ekran, 199)
        elif sayfa != "mac":
            perde(ekran, 217)
    SAYFALAR[sayfa](ekran, oyun)
    if sayfa not in ("ana", "mac", "mola", "cikis", "sonuc"):
        geri_tusu(ekran, oyun)
    if oyun.bildirim_sure > 0:
        cerceve(ekran, (384, 12, 512, 46), BAKIR, GECE)
        yaz(ekran, oyun.bildirim, 640, 35, 20, PARLAK)
    if sayfa == "mac" and oyun.evre == "ac" and oyun.kayit["sarsinti"] and hareket:
        t = oyun.sure - DONMA
        if 0 < t < 0.27:
            buyukluk = 12 * (1 - t / 0.27) ** 2
            ekran.scroll(round(buyukluk * sin(130 * t)), round(buyukluk * cos(100 * t)))
    if oyun.eski is not None:
        oran = yumusat(oyun.sayfa_sure / 0.31)
        if oran >= 1 or not hareket:
            oyun.eski = None
        else:
            oyun.eski.set_alpha(round(255 * (1 - oran)))
            ekran.blit(oyun.eski, (0, 0))
