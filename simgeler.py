"""Küçük boyutlarda da okunması için önce büyük çizilen özgün simgeler."""

from functools import lru_cache
from math import cos, pi, sin

import pygame


@lru_cache(maxsize=170)
def simge(ad, boy, renk):
    """64 birimlik çizimi örnekleyerek istenen renkte ve boyutta döndürür."""
    resim = pygame.Surface((256, 256), pygame.SRCALPHA)

    def nokta(x, y):
        """Bir noktayı çalışma ölçeğine taşır."""
        return round(4 * x), round(4 * y)

    def yol(*noktalar, kalinlik=3, kapali=False):
        """Uçları birleşebilen bir çizgi çizer."""
        pygame.draw.lines(resim, renk, kapali, [nokta(*p) for p in noktalar], int(kalinlik * 4))

    def dolu(*noktalar):
        """Köşelerin içinde kalan alanı boyar."""
        pygame.draw.polygon(resim, renk, [nokta(*p) for p in noktalar])

    def daire(x, y, yaricap, kalinlik=0):
        """Halka veya dolu daire çizer."""
        pygame.draw.circle(resim, renk, nokta(x, y), yaricap * 4, kalinlik * 4)

    def isinlar(sayi, ic, dis):
        """Güneş veya dişli çevresine eş aralıklı uçlar koyar."""
        for i in range(sayi):
            a = 2 * pi * i / sayi
            dolu(
                (32 + cos(a - 0.17) * ic, 32 + sin(a - 0.17) * ic),
                (32 + cos(a) * dis, 32 + sin(a) * dis),
                (32 + cos(a + 0.17) * ic, 32 + sin(a + 0.17) * ic),
            )

    if ad == "kilic":
        for yon in (-1, 1):

            def cevir(x, y, yon=yon):
                """İkinci kılıcı ortadaki eksene göre yansıtır."""
                return 32 + (x - 32) * yon, y

            dolu(cevir(6, 5), cevir(18, 9), cevir(46, 38), cevir(39, 45), cevir(10, 17))
            yol(cevir(32, 51), cevir(52, 32), kalinlik=4)
            yol(cevir(42, 42), cevir(55, 55), kalinlik=5)
            daire(*cevir(55, 55), 4)
    elif ad == "kupa":
        yol((17, 14), (6, 14), (8, 25), (15, 32), (25, 35), kalinlik=4)
        yol((46, 14), (58, 14), (56, 25), (49, 32), (40, 35), kalinlik=4)
        dolu(
            (14, 7),
            (50, 7),
            (46, 28),
            (40, 36),
            (35, 39),
            (34, 46),
            (42, 51),
            (22, 51),
            (30, 46),
            (29, 39),
            (24, 36),
            (18, 28),
        )
        yol((18, 56), (46, 56), kalinlik=4)
        pygame.draw.polygon(
            resim, (0, 0, 0, 0), [nokta(x, y) for x, y in [(32, 12), (38, 21), (32, 30), (26, 21)]]
        )
    elif ad == "simsek":
        dolu((39, 2), (9, 36), (28, 35), (21, 62), (55, 25), (36, 26))
    elif ad == "ayar":
        daire(32, 32, 22, 6)
        daire(32, 32, 10, 4)
        for i in range(8):
            a = i * pi / 4
            yol((32 + 19 * cos(a), 32 + 19 * sin(a)), (32 + 28 * cos(a), 32 + 28 * sin(a)), kalinlik=7)
    elif ad in ("gunes", "muhur", "kivilcim"):
        isinlar(16 if ad == "gunes" else 8, 18, 31)
        daire(32, 32, 19, 3)
        daire(32, 32, 14, 1)
        dolu((32, 20), (37, 32), (32, 44), (27, 32))
    elif ad == "ay":
        daire(31, 31, 24)
        pygame.draw.circle(resim, (0, 0, 0, 0), nokta(39, 22), 86)
        dolu((43, 12), (48, 22), (43, 32), (38, 22))
    elif ad == "kalkan":
        yol((32, 4), (55, 13), (50, 40), (32, 59), (14, 40), (9, 13), kapali=True, kalinlik=4)
        dolu((32, 11), (32, 49), (44, 36), (48, 17))
    elif ad == "alev":
        dolu(
            (35, 2),
            (38, 29),
            (50, 21),
            (54, 41),
            (47, 53),
            (35, 60),
            (41, 43),
            (32, 34),
            (25, 45),
            (30, 60),
            (14, 51),
            (10, 34),
            (22, 15),
            (22, 28),
        )
    elif ad == "ruzgar":
        for i in range(3):
            yol(
                (7 + i * 4, 18 + i * 14),
                (40 - i * 4, 18 + i * 14),
                (52 - i * 4, 10 + i * 14),
                (55 - i * 4, 16 + i * 14),
                kalinlik=5,
            )
    elif ad == "tas":
        yol((4, 42), (16, 18), (36, 10), (53, 21), (60, 43), (43, 53), (20, 52), kapali=True, kalinlik=4)
        yol((16, 18), (32, 27), (53, 21))
        yol((32, 27), (43, 52))
        yol((20, 52), (32, 27))
        dolu((10, 41), (18, 25), (26, 29), (18, 47))
    elif ad == "kagit":
        yol((13, 5), (38, 5), (52, 19), (52, 58), (13, 58), kapali=True, kalinlik=4)
        dolu((36, 6), (36, 21), (51, 21))
        yol((21, 31), (44, 31))
        yol((21, 41), (40, 41))
    elif ad == "makas":
        for x in (17, 47):
            daire(x, 48, 11, 4)
        dolu((6, 4), (15, 8), (45, 40), (40, 43), (9, 15))
        dolu((58, 4), (49, 8), (19, 40), (24, 43), (55, 15))
        daire(32, 29, 5)
    elif ad == "mola":
        for x in [22, 42]:
            yol((x, 11), (x, 53), kalinlik=10)
    elif ad == "geri":
        yol((32, 12), (10, 32), (32, 52), kalinlik=5)
        yol((11, 32), (58, 32), kalinlik=5)
    elif ad == "ileri":
        dolu((15, 7), (54, 32), (15, 57))
    elif ad == "onay":
        yol((7, 34), (26, 51), (57, 13), kalinlik=6)
    elif ad == "kilit":
        daire(32, 24, 16, 4)
        yol((11, 26), (53, 26), (53, 56), (11, 56), kapali=True, kalinlik=4)
        daire(32, 40, 4)
    return pygame.transform.smoothscale(resim, (boy, boy))
