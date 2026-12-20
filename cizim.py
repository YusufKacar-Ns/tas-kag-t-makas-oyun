"""Metin, ışık, resim ve düğme için ortak çizim araçları."""

from functools import lru_cache
from math import cos, sin
from pathlib import Path

import pygame

from simgeler import simge

VERI = Path(__file__).resolve().parent / "veri"
BOYUT = (1280, 720)
AK = (255, 247, 222)
ALTIN = (246, 200, 120)
PARLAK = (255, 233, 167)
BAKIR = (155, 115, 65)
GUMUS = (193, 203, 198)
YESIM = (100, 242, 217)
KOR = (255, 130, 95)
GECE = (5, 16, 21)
CIZGI = (93, 93, 77)
TIPLER = {
    "baslik": "Tutulma-Bold",
    "duz": "Barlow-SemiBold",
    "kalin": "Barlow-Bold",
    "dar": "BarlowCondensed-Bold",
}
HAMLE_ADI = ("TAŞ", "KÂĞIT", "MAKAS")
ISARET = ("tas", "kagit", "makas")


def sinirla(x):
    """Bir ilerleme oranını sıfır ile bir arasında tutar."""
    return min(1.0, max(0.0, x))


def yumusat(x):
    """Hareketin iki ucunda hızı sıfıra düşürür."""
    x = sinirla(x)
    return x * x * (3 - 2 * x)


def karistir(a, b, oran):
    """İki renk arasında ara renk seçer."""
    return tuple(round(i + (j - i) * oran) for i, j in zip(a, b))


def koy(ekran, resim, x, y):
    """Görselin merkezini verilen noktaya yerleştirir."""
    ekran.blit(resim, resim.get_rect(center=(round(x), round(y))))


@lru_cache(maxsize=28)
def gorsel(ad):
    """Arka plan veya el karesini yalnızca ilk kullanımda okur."""
    return pygame.image.load(VERI / (ad + ".png")).convert_alpha()


@lru_cache(maxsize=40)
def portre(sira, boy, yuvarlak=True):
    """Dört maskeyi ve ana kahramanın yüzünü kaynak resimlerinden alır."""
    if sira == -1:
        resim = gorsel("resim/tilki").subsurface((948, 4, 482, 482))
    else:
        resim = gorsel("resim/maskeler").subsurface((sira % 2 * 627 + 4, sira // 2 * 627 + 4, 618, 618))
    if yuvarlak:
        resim = resim.copy()
        maske = pygame.Surface(resim.get_size(), pygame.SRCALPHA)
        r = resim.get_width() // 2
        pygame.draw.circle(maske, "white", (r, r), r)
        resim.blit(maske, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    return pygame.transform.smoothscale(resim, (boy, boy))


@lru_cache(maxsize=80)
def tip(boy, tur):
    """Yazı tipini boyuta göre bellekte tutar."""
    return pygame.font.Font(VERI / "yazi" / (TIPLER[tur] + ".ttf"), boy)


@lru_cache(maxsize=430)
def metin_resmi(metin, boy, renk, tur, aralik=0):
    """Harf aralığını ve metalik başlıklardaki ışık geçişini uygular."""
    yazi = tip(boy, tur)
    boya = AK if renk == "varak" else renk
    if aralik:
        en = sum(yazi.size(h)[0] + aralik for h in metin)
        resim = pygame.Surface((en + 8, yazi.get_height() + 12), pygame.SRCALPHA)
        x = 2
        for h in metin:
            resim.blit(yazi.render(h, True, boya), (x, 2))
            x += yazi.size(h)[0] + aralik
    else:
        resim = yazi.render(metin, True, boya)
    resim = resim.subsurface(resim.get_bounding_rect()).copy()
    if renk == "varak":
        boya = pygame.Surface(resim.get_size())
        for y in range(resim.get_height()):
            t = y / resim.get_height()
            isik = 0.84 - 0.33 * t + 0.16 * cos(6 * t - 1.5) + 0.16 * sin(t * 10) ** 10
            c = karistir((166, 94, 32), (255, 255, 241), sinirla(isik))
            pygame.draw.line(boya, c, (0, y), (resim.get_width(), y))
        if boy >= 40:
            # Küçük pırıltılar, düz metal geçişinin üzerine doku verir.
            for i in range(resim.get_width() * 3):
                x = (i * 37) % resim.get_width()
                y = (i * 149 + x * x) % resim.get_height()
                boya.set_at((x, y), karistir(boya.get_at((x, y)), PARLAK if i % 2 else BAKIR, 0.32))
        resim.blit(boya, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
    return resim


def yaz(ekran, metin, x, y, boy, renk=AK, tur="kalin", hiza="orta", aralik=0, golge=0, en=0):
    """Metni hizalar, gerekiyorsa taşırmadan sığdırır."""
    metin = str(metin)
    if not metin:
        return
    resim = metin_resmi(metin, boy, renk, tur, aralik)
    while en and resim.get_width() > en and boy > 10:
        boy -= 1
        resim = metin_resmi(metin, boy, renk, tur, aralik)
    alan = resim.get_rect(center=(round(x), round(y)))
    if hiza == "sol":
        alan.left = round(x)
    if hiza == "sag":
        alan.right = round(x)
    if golge:
        ekran.blit(metin_resmi(metin, boy, (1, 6, 9), tur, aralik), alan.move(1, golge))
    ekran.blit(resim, alan)


@lru_cache(maxsize=48)
def sis(en, boy, renk, saydamlik):
    """Tek renkli yarı saydam yüzeyi sonraki karelerde tekrar kullanır."""
    kat = pygame.Surface((en, boy))
    kat.fill(renk)
    kat.set_alpha(saydamlik)
    return kat


def perde(ekran, miktar=180, renk=GECE):
    """Arka plandaki dikkati azaltır."""
    ekran.blit(sis(*BOYUT, renk, miktar), (0, 0))


@lru_cache(maxsize=24)
def golgelik(en, boy, ust, alt, renk=GECE):
    """Dikey olarak koyulaşan bir gölge hazırlar."""
    kat = pygame.Surface((1, boy), pygame.SRCALPHA)
    for y in range(boy):
        kat.set_at((0, y), (*renk, round(ust + (alt - ust) * y / boy)))
    return pygame.transform.scale(kat, (en, boy))


@lru_cache(maxsize=70)
def hale(en, boy, renk):
    """Kenarları yumuşayan eliptik bir ışık üretir."""
    kat = pygame.Surface((164, 164))
    for r in range(82, 0, -1):
        pygame.draw.circle(kat, karistir((0, 0, 0), renk, (1 - r / 82) ** 2), (82, 82), r)
    return pygame.transform.smoothscale(kat, (en, boy))


def isik(ekran, x, y, en, boy, renk):
    """Işık dokusunu eklemeli renk karışımıyla sahneye bindirir."""
    ekran.blit(
        hale(en, boy, renk), (round(x - en / 2), round(y - boy / 2)), special_flags=pygame.BLEND_RGB_ADD
    )


def baklava(ekran, x, y, r, renk, kalinlik=0):
    """Odak ve puanlar için eşkenar dörtgen çizer."""
    p = [(x, y - r), (x + r, y), (x, y + r), (x - r, y)]
    pygame.draw.polygon(ekran, renk, p, kalinlik)
    pygame.draw.aalines(ekran, renk, True, p)


def serit(ekran, x, y, en, renk=BAKIR):
    """İki ucu incelen, ortası süslü ayırıcı çizer."""
    for yon in (-1, 1):
        pygame.draw.aaline(ekran, renk, (x + yon * 11, y), (x + yon * en / 2, y))
        baklava(ekran, x + yon * 14, y, 2, renk)
    baklava(ekran, x, y, 6, renk, 1)
    baklava(ekran, x, y, 2, ALTIN)


def cerceve(ekran, alan, renk, dolgu=None, kes=9):
    """Köşeleri kesik bir levha ve ince dış hat çizer."""
    a = pygame.Rect(alan)
    x, y, u, v = a.left, a.top, a.right - 1, a.bottom - 1
    p = [
        (x + kes, y),
        (u - kes, y),
        (u, y + kes),
        (u, v - kes),
        (u - kes, v),
        (x + kes, v),
        (x, v - kes),
        (x, y + kes),
    ]
    if dolgu:
        pygame.draw.polygon(ekran, dolgu, p)
    pygame.draw.aalines(ekran, renk, True, p)


def tus(ekran, ad, x, y, renk=ALTIN, boy=18):
    """Klavye kısayolunu fiziksel bir tuş biçiminde gösterir."""
    en = max(28, tip(boy, "dar").size(ad)[0] + 15)
    cerceve(ekran, (x - en // 2, y - 13, en, 27), renk, GECE, 4)
    yaz(ekran, ad, x, y, boy, renk, "dar")


def dugme(ekran, oyun, kod, alan, metin, sim=None, kisayol=None, boy=22):
    """Ortak fare alanını kaydeder ve etkin düğmeye altın ışık düşürür."""
    a = pygame.Rect(alan)
    oyun.tuslar.append((kod, a))
    secili = oyun.odak == kod
    renk = PARLAK if secili else GUMUS
    cerceve(ekran, a, ALTIN if secili else CIZGI, (20, 50, 51) if secili else GECE)
    if secili:
        isik(ekran, *a.center, a.width - 4, a.height - 6, (54, 41, 16))
        cerceve(ekran, a.inflate(-8, -8), BAKIR, kes=7)
        for x in (a.left, a.right - 1):
            baklava(ekran, x, a.centery, 6, ALTIN)
    if sim:
        koy(ekran, simge(sim, min(a.height - 19, 46), ALTIN if secili else GUMUS), a.x + 44, a.centery)
    if kisayol:
        tus(ekran, kisayol, a.right - 33, a.centery, renk)
    yaz(
        ekran,
        metin,
        a.centerx + (18 if sim and not kisayol else 0),
        a.centery,
        boy,
        renk,
        "baslik",
        en=a.width - (121 if kisayol else 77 if sim else 30),
    )


def geri_tusu(ekran, oyun, ad="Geri"):
    """Sayfa dönüşünü fareden ve Esc tuşundan erişilebilir kılar."""
    a = pygame.Rect(40, 31, 142, 47)
    oyun.koseler.append(("geri", a))
    renk = PARLAK if oyun.uzerinde == "geri" else GUMUS
    koy(ekran, simge("geri", 27, renk), 61, 54)
    yaz(ekran, ad, 87, 54, 21, renk, "kalin", "sol")


def ust_baslik(ekran, ust, ana):
    """Alt sayfaların bölüm adını ve ana başlığını hizalar."""
    yaz(ekran, ust, 640, 43, 18, ALTIN, "kalin", aralik=4)
    yaz(ekran, ana, 640, 102, 47, "varak", "baslik", golge=3)
    serit(ekran, 640, 152, 420)


def gosterge(ekran, x, y, en, oran, renk=ALTIN):
    """Deneyimi, süreyi veya sesi ince bir çubukla gösterir."""
    pygame.draw.rect(ekran, (57, 67, 67), (x, y, en, 5))
    son = int(en * sinirla(oran))
    if son:
        pygame.draw.rect(ekran, renk, (x, y, son, 5))
        baklava(ekran, x + son, y + 2, 5, PARLAK)
