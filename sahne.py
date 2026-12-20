"""Tutulma manzarası, zırhların hareketi ve kutlamanın parçacıkları."""

from functools import lru_cache
from math import cos, exp, pi, sin, sqrt

import pygame

from cizim import (
    AK,
    ALTIN,
    GECE,
    KOR,
    VERI,
    YESIM,
    golgelik,
    gorsel,
    isik,
    karistir,
    koy,
    yumusat,
)
from kurallar import HAMLELER

IZLER = (YESIM, (141, 190, 255), (248, 155, 255))
DONMA = 0.078
VURUS = 0.266
ACILMA = 0.17
SAYIM = VURUS * 3 + ACILMA


MEKANLAR = ("zirve", "gol", "yanardag", "gok")


@lru_cache(maxsize=6)
def manzara(ad):
    """Kaynak tabloyu hareket payıyla ölçekler ve yazı altında gölgelendirir."""
    resim = pygame.image.load(VERI / "resim" / (ad + ".png"))
    resim = pygame.transform.smoothscale(resim, (1320, 743)).convert()
    if ad in ("tilki", "kupa"):
        sol = pygame.transform.rotate(golgelik(743, 700, 0, 177, (2, 10, 15)), -90)
        resim.blit(sol, (0, 0))
        resim.blit(golgelik(1320, 166, 0, 226), (0, 577))
    else:
        resim.blit(golgelik(1320, 185, 248, 0, (3, 11, 18)), (0, 0))
        resim.blit(golgelik(1320, 287, 0, 247, (2, 9, 15)), (0, 456))
        resim.blit(golgelik(1320, 166, 0, 177), (0, 577))
    return resim


def arka_plan(ekran, oyun, kapak=False):
    """Paralaksı, gündüz ışığını, uçuşan közleri ve yaprakları çizer."""
    t = oyun.zaman if oyun.kayit["hareket"] else 0
    x = round(5 * sin(t * 0.26) + oyun.bakis[0]) if t else 0
    y = round(3 * sin(t * 0.38) + oyun.bakis[1]) if t else 0
    ad = "tilki" if kapak else "zirve"
    if oyun.sayfa in ("mac", "sonuc", "incele"):
        ad = MEKANLAR[oyun.sira]
    if oyun.sayfa == "sonuc" and oyun.mac.odul["kupa"]:
        ad = "kupa"
    ekran.blit(manzara(ad), (x - 20, y - 11))
    if kapak:
        isik(ekran, 906 + x, 209 + y, 82 + int(6 * sin(3 * t)), 58, (7, 81, 74))
        isik(ekran, 738 + x, 233 + y, 236, 301, (34, 14, 2))
    elif ad == "kupa":
        isik(ekran, 922 + x, 248 + y, 150, 37, (16, 72, 73))
        isik(ekran, 931 + x, 91 + y, 633, 182, (72, 47, 12))
    else:
        renk = (5, 28, 47) if ad == "gol" else (58, 31, 8)
        isik(ekran, 648 + x, 173 + y, 245, 122, renk)
        for i in (-1, 1):
            isik(ekran, 640 + i * 585 + x, 431 + y, 140, 180, (58, 25, 2))
    if not t:
        return
    for i in range(65):
        x = (i * 873.1 + t * (21 + i % 8 * 5)) % 1340 - 30
        y = 670 - (i * 231.7 + t * (35 + i % 9)) % 700 + 17 * sin(t + i)
        if ad in ("tilki", "kupa") and x < 525:
            continue
        a = t * 1.78 + i * 13.2
        if i % 7:
            c = karistir((99, 56, 26), (255, 222, 128), 0.5 + 0.48 * sin(a))
            pygame.draw.aaline(ekran, c, (x, y), (x + 1 + i % 3, y - 1 - i % 2))
            if i % 4 == 0:
                isik(ekran, x, y, 23, 23, (73, 41, 10))
        else:
            u, v = 10 * cos(a), 5 * sin(a)
            renk = {"gol": (194, 242, 221), "yanardag": (237, 51, 24), "gok": (237, 196, 129)}.get(
                ad, (204, 123, 40)
            )
            pygame.draw.polygon(
                ekran, renk, [(x - u, y - v), (x - v, y + 3), (x + u, y + v), (x, y - 2)]
            )
            pygame.draw.aaline(ekran, ALTIN, (x - u, y - v), (x + u, y + v))


@lru_cache(maxsize=32)
def el_resmi(sag, hamle, kare, aci, olcek):
    """Bir Blender karesini bilekten döndürür ve sağ eli aynalar."""
    if not kare or not hamle:
        hamle = kare = 0
    resim = gorsel(f"el/{int(sag)}{hamle}{kare}")
    resim = pygame.transform.rotozoom(resim, aci, olcek)
    return pygame.transform.flip(resim, True, False) if sag else resim


def on_yukle():
    """İlk vuruşta disk gecikmesini önlemek için eklem karelerini hazırlar."""
    for taraf in range(2):
        gorsel(f"el/{taraf}00")
        for hamle in (1, 2):
            for i in range(1, 7):
                gorsel(f"el/{taraf}{hamle}{i}")


def eli_koy(ekran, sag, hamle, kare, uc, y, aci, olcek):
    """Parmak ucunu sabit hedefte tutarak farklı uzunlukta elleri hizalar."""
    aci = round(aci)
    r = aci * pi / 180
    uzunluk = (359 + (0, 152, 137)[hamle] * sin(kare * pi / 12)) * olcek
    x = uc - cos(r) * uzunluk
    y += sin(r) * uzunluk - 9
    resim = el_resmi(sag, hamle, kare, aci, olcek)
    koy(ekran, resim, 1280 - x if sag else x, y)


def eller(ekran, oyun):
    """Bekleme, üç vuruş, öne atılma, donma ve geri tepmeyi zamanlar."""
    hareket = oyun.kayit["hareket"]
    t = oyun.sure
    for sag in (False, True):
        dalga = sin(oyun.zaman * 2.2 + sag * 1.3) if hareket else 0
        uc, y, aci = 470 + 6 * dalga, 305 + 8 * dalga, 11
        hamle, kare, olcek = 0, 0, 0.96
        if oyun.evre == "say" and t < 3 * VURUS and hareket:
            salinim = sin(pi * ((t / VURUS) % 1))
            uc -= 53 * salinim
            y += 27 - 90 * salinim
            aci += 12 * salinim
        elif oyun.evre == "ac" or (oyun.evre == "say" and t >= 3 * VURUS):
            acildi = oyun.evre == "ac"
            son = oyun.mac.turlar[-1] if acildi else (oyun.hamle, oyun.mac.bilgisayar, 0)
            hamle = HAMLELER.index(son[sag]) if son[sag] else 0
            oran = 1 if acildi else yumusat((t - 3 * VURUS) / ACILMA)
            if not hareket:
                oran = int(acildi)
            kare = round(6 * oran)
            hedef = (0.95, 0.78, 0.80)[hamle]
            olcek = round(0.96 + (hedef - 0.96) * (kare / 6), 2) if hamle else hedef
            uc = 466 + 174 * oran
            y = 329 - oran * 31
            aci = 11 - 10 * oran
            if acildi:
                sure = max(0, t - DONMA)
                yon = -1 if sag else 1
                kazanc = son[2] * yon
                itis = yumusat(sure / 0.29)
                esneme = sin(sure * 19) * exp(-sure * 8) if hareket else 0
                if not hareket:
                    itis = 1
                uc -= (91 - 40 * kazanc) * itis + esneme * 45
                if son[sag] is None:
                    uc = 312 - 70 * itis
                y += (25 - 27 * kazanc) * itis + 12 * esneme
                aci += (4 + 3 * kazanc) * itis
                if sure > 0.28 and hareket:
                    y += dalga * 3
        if oyun.evre == "sec" and hareket:
            uc -= 130 * (1 - yumusat(oyun.sayfa_sure / 0.46))
            if oyun.mac.turlar and oyun.sayfa_sure > 0.46 and t < 0.2:
                son = oyun.mac.turlar[-1][sag]
                if son:
                    hamle = HAMLELER.index(son)
                    kare = round(6 * (1 - yumusat(t / 0.2)))
                    olcek = round(0.96 + ((0.96, 0.78, 0.80)[hamle] - 0.96) * kare / 6, 2)
                    uc -= 38 * sin(pi * t / 0.2)
                    y += 23 * sin(pi * t / 0.2)
        renk = (70, 15, 4) if sag else (1, 48, 47)
        isik(ekran, 1280 - uc if sag else uc, y, 335, 326, renk)
        eli_koy(ekran, sag, hamle, kare, uc, y, aci, olcek)


def carpma(ekran, oyun):
    """Darbede kayan ince ışık çizgileri ve yönlü kıvılcımlar saçar."""
    t = max(0, oyun.sure - DONMA)
    if t > 0.76 or not oyun.kayit["hareket"] or oyun.mac.turlar[-1][0] is None:
        return
    sonuc = oyun.mac.turlar[-1][2]
    renk = {1: IZLER[oyun.kayit["iz"]], -1: KOR, 0: ALTIN}[sonuc]
    u = t / 0.76
    if t < 0.19:
        isik(ekran, 640, 296, 745, 61, (239, 201, 132))
        isik(ekran, 640, 296, 258, 254, (255, 245, 198))
    kat = pygame.Surface((1080, 570), pygame.SRCALPHA)
    for i in range(79):
        a = i * 2.4
        r = 15 + (75 + i * 5.4) * sqrt(u)
        x = 540 + cos(a) * r + u * 117 * sonuc
        y = 296 + sin(a) * r * 0.78 + u * u * 184
        uzun = (9 + i % 7 * 13) * (1 - u) ** 3
        c = AK if i % 3 else renk
        pygame.draw.line(kat, c, (x, y), (x + cos(a) * uzun, y + sin(a) * uzun), 1 + i % 3)
    if u < 0.48:
        pygame.draw.circle(kat, ALTIN, (540, 296), int(35 + 319 * sqrt(u)), 2)
    # Her kazanan hamlenin dağılma biçimi farklıdır.
    hamle = oyun.mac.turlar[-1][int(sonuc < 0)]
    if sonuc and hamle == "Makas":
        for yon in (-1, 1):
            boy = 60 + 320 * sqrt(u)
            pygame.draw.polygon(
                kat,
                AK,
                [
                    (540 - boy, 296 - yon * boy * 0.6),
                    (534, 298),
                    (540 + boy, 296 + yon * boy * 0.6),
                    (546, 294),
                ],
            )
    elif sonuc:
        for i in range(23):
            a = i * 2.4
            x = 540 + cos(a) * (74 + i * 17) * sqrt(u) + u * 120 * sonuc
            y = 296 + sin(a) * (60 + i * 10) * sqrt(u) + 201 * u * u
            if hamle == "Kâğıt":
                d = 14 * cos(a + 12 * u)
                pygame.draw.polygon(
                    kat, AK, [(x - d, y - 4), (x + d, y - 9), (x + d + 3, y), (x - d + 1, y + 7)]
                )
            else:
                pygame.draw.polygon(kat, renk, [(x - 7, y - 2), (x, y - 11), (x + 8, y + 8)])
    kat.set_alpha(round(255 * (1 - u) ** 1.8))
    ekran.blit(kat, (100, 0))


def kutla(ekran, sure, sampiyon):
    """İki yandan fırlayan altın pulları yerçekimiyle tekrar aşağı indirir."""
    for i in range(145 if sampiyon else 96):
        t = sure - (i % 18) * 0.032
        if not 0 < t < 3.4:
            continue
        yon = 1 if i % 2 else -1
        x = 640 - yon * 651 + yon * t * (122 + i * 37 % 475)
        y = 650 - t * (600 + i * 149 % 651) + 391 * t * t
        a = t * (6 + i % 11) + i
        u, v = 7 * sin(a), 3 * cos(a * 0.77)
        c = [AK, ALTIN, (237, 141, 56), YESIM][i % 4]
        if sampiyon and x < 555:
            c = karistir(GECE, c, 0.39)
        if not sampiyon and 400 < x < 880:
            c = karistir(GECE, c, 0.45)
        pygame.draw.polygon(ekran, c, [(x - u, y - v), (x + v, y - u), (x + u, y + v), (x - v, y + u)])
